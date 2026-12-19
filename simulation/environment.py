from pogema import pogema_v0
from pogema import GridConfig
from pogema import AnimationMonitor
import numpy as np
from agents.agent import Agent
from agents.profile import AGENT_PROFILES
from simulation.observation import ObservationProcessor
from simulation.obstacles.obstacle_manager import ObstacleManager
from simulation.blockages import BlockageManager
from simulation.maps import WAREHOUSE_MAP

class AdaptiveMAPFEnvironment:
    def __init__(self, n_agents=5,max_steps=200,seed=42,n_dynamic_obstacles=3):
        self.current_step = 0
        self.n_agents=[
            Agent(
                agent_id=i,
                profile=AGENT_PROFILES[
                    i % len(AGENT_PROFILES)
                ])
                for i in range(n_agents)
        ]
        self.max_radius=max(profile.sensing_radius for profile in AGENT_PROFILES)
        self.observation_processor=(ObservationProcessor(self.max_radius))
        self.config=GridConfig(
            map=WAREHOUSE_MAP,
            num_agents=n_agents,
            max_episode_steps=max_steps,
            seed=seed,
            collision_system="soft",
            on_target="nothing",
            obs_radius=self.max_radius,
            observation_type="default",
            )
        self.env=AnimationMonitor(
            pogema_v0(
                grid_config=self.config
                ))
        self.obstacle_manager=ObstacleManager(
            warehouse_map=WAREHOUSE_MAP,
            n_obstacles=n_dynamic_obstacles,
            movement_interval=2,
            seed=seed
        )
        self.blockage_manager=BlockageManager(
            free_cells=self.obstacle_manager.free_cells_set,
            generation_interval=15,
            blockage_duration=8,
            max_blockages=2,
            seed=seed
        )
        self.temporary_blocked=[False]*len(self.n_agents)
    def process_observations(self,observations):
        processed_observations=[]
        positions=self.get_agent_positions()
        for agent,observation,position in zip(self.n_agents,observations,positions):
            processed=(self.observation_processor.process(observation,agent.profile))
            dynamic_observation=self.get_dynamic_observation(position,agent.profile)
            combined=np.concatenate([processed,dynamic_observation[None,:,:]],axis=0)
            processed_observations.append(combined)
        return processed_observations

    def process_actions(self,actions):
        self.temporary_blocked=[False]*len(self.n_agents)
        if(len(actions)!=len(self.n_agents)):
            raise ValueError(f"Expected {len(self.n_agents)} actions, got {len(actions)}")
        processed_actions=[]
        positions=self.get_agent_positions()
        dynamic_positions=(self.obstacle_manager.get_positions())
        self.dynamic_blocked=[False]*len(self.n_agents)

        for i,(agent,action) in enumerate(zip(self.n_agents,actions)):
            action=int(action)
            if(not 0<= action <len(self.config.MOVES)):
                raise ValueError(f"Invalid action {action} for agent {i}")
            if(not agent.can_move(self.current_step)):
                processed_actions.append(0)
                continue
            dr,dc=self.config.MOVES[action]
            r,c=positions[i]
            candiate=(r+dr,c+dc)
            if(self.blockage_manager.is_blocked(candiate)):
                processed_actions.append(0)
                self.temporary_blocked[i]=True
                continue
            if(candiate in dynamic_positions):
                processed_actions.append(0)
                self.dynamic_blocked[i]=True
            else:
                processed_actions.append(action)
        return processed_actions

    def reset(self):
        self.current_step=0
        for agent in self.n_agents:
            agent.reset()
        observations,infos= self.env.reset()
        self.obstacle_manager.reset(self.get_agent_positions())
        self.blockage_manager.reset()
        self.temporary_blocked=[False]*len(self.n_agents)
        observations=self.process_observations(observations)
        return observations, infos


    def step(self, actions):
        executed_actions=self.process_actions(actions)
        self.current_step+=1
        (observations, rewards, terminated, truncated, infos) = self.env.step(executed_actions)

        self.obstacle_manager.step(current_step=self.current_step,agent_positions=self.get_agent_positions(),blocked_cells=self.blockage_manager.get_positions())
        self.blockage_manager.update(current_step=self.current_step,agent_position=self.get_agent_positions(),
    dynamic_obstacle_positions=self.obstacle_manager.get_positions()
)

        for i,agent in enumerate(self.n_agents):
            if(not agent.completed):
                agent.update(rewards[i],terminated[i])
            infos[i]["requested_action"]=actions[i]
            infos[i]["executed_action"]=(executed_actions[i])
            infos[i]["agent_type"]=(agent.profile.name)
            infos[i]["dynamic_obstacle_blocked"]=self.dynamic_blocked[i]
            infos[i]["dynamic_obstacle_position"]=self.obstacle_manager.get_positions()
            infos[i]["temporary_blocked"]=self.temporary_blocked[i]
        observations=self.process_observations(observations)
        return observations, rewards, terminated, truncated, infos

    def render(self):
        return self.env.render()
    
    def save_animation(self,path):
        self.env.save_animation(path)

    def close(self):
        self.env.close()

    def get_agent_positions(self):
        grid=self.env.unwrapped.grid
        return [tuple(position) for position in grid.get_agents_xy(
            ignore_borders=True)]

    def get_dynamic_observation(self,agent_position,profile):
        window_size=2*self.max_radius+1
        channel=np.zeros(
            (window_size,window_size),
            dtype=np.float32
        )
        ar,ac=agent_position
        blocked_positions=(set(self.obstacle_manager.get_positions())|set(self.blockage_manager.get_positions()))
        for r,c in blocked_positions:
            dr=r-ar
            dc=c-ac
            if(abs(dr)<=profile.sensing_radius and abs(dc)<=profile.sensing_radius):
                local_r=dr+self.max_radius
                local_c=dc+self.max_radius
                channel[local_r,local_c]=1.0
        return channel
