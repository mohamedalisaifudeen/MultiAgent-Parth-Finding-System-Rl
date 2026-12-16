from pogema import pogema_v0
from pogema import GridConfig
from pogema import AnimationMonitor

from agents.agent import Agent
from agents.profile import AGENT_PROFILES
from simulation.observation import ObservationProcessor

from simulation.maps import WAREHOUSE_MAP

class AdaptiveMAPFEnvironment:
    def __init__(self, n_agents=5,max_steps=200,seed=42):
        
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
    def process_observations(self,observations):
        return [
            self.observation_processor.process(observation,agent.profile)
            for agent,observation in zip(self.n_agents,observations)
        ]

    def process_actions(self,actions):
        if(len(actions)!=len(self.n_agents)):
            raise ValueError(f"Expected {len(self.n_agents)} actions, got {len(actions)}")
        processed_actions=[]
        for agent,action in zip(self.n_agents,actions):
            if(agent.can_move(self.current_step)):
                processed_actions.append(action)
            else:
                processed_actions.append(0)
        return processed_actions

    def reset(self):
        self.current_step=0
        for agent in self.n_agents:
            agent.reset()
        observations,infos= self.env.reset()
        observations=self.process_observations(observations)
        return observations, infos


    def step(self, actions):
        self.current_step+=1
        executed_actions=self.process_actions(actions)
        (observations, rewards, terminated, truncated, infos) = self.env.step(executed_actions)

        for i,agent in enumerate(self.n_agents):
            agent.update(rewards[i],terminated[i])
            infos[i]["requested_action"]=actions[i]
            infos[i]["executed_action"]=(executed_actions[i])
            infos[i]["agent_type"]=(agent.profile.name)
        observations=self.process_observations(observations)
        return observations, rewards, terminated, truncated, infos

    def render(self):
        return self.env.render()
    
    def save_animation(self,path):
        self.env.save_animation(path)

    def close(self):
        self.env.close()
        

