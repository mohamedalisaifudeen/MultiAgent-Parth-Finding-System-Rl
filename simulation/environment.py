from pogema import pogema_v0
from pogema import GridConfig
from pogema import AnimationMonitor

from simulation.maps import WAREHOUSE_MAP

class AdaptiveMAPFEnvironment:
    def __init__(self, n_agents=5,obs_radius=5,max_steps=200,seed=42):
        self.n_agents = n_agents
        self.config=GridConfig(
            map=WAREHOUSE_MAP,
            num_agents=n_agents,
            obs_radius=obs_radius,
            max_episode_steps=max_steps,
            seed=seed,
            collision_system="soft",
            on_target="nothing")
        self.env=AnimationMonitor(pogema_v0(self.config))

    def reset(self):
        return self.env.reset()

    def step(self, actions):
        return self.env.step(actions)

    def render(self):
        return self.env.render()
    def save_animation(self,path):
        self.env.save_animation(path)

    def close(self):
        self.env.close()
        

