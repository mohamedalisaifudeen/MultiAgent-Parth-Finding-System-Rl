from pathlib import Path
import numpy as np
from simulation.environment import AdaptiveMAPFEnvironment

def main():
    env=AdaptiveMAPFEnvironment(n_agents=6, max_steps=200, seed=42)
    observations,infos=env.reset()

    rng=np.random.default_rng(42)

    print("\n Agent Configurations:\n")
    for agent in env.n_agents:
        print(f"Agent ID: {agent.agent_id}, Profile: {agent.profile.name}, Sensing Radius: {agent.profile.sensing_radius}, Movement Interval: {agent.profile.movement_interval}")

    print("-"*40)

    try:
        while True:
            actions=[int(rng.integers(0,5)) for _ in range(len(env.n_agents))]
            (observations, rewards,terminated,truncated,infos) = env.step(actions)
            print(f"\nStep: {env.current_step}, Rewards: {rewards}")
            for i,info in enumerate(infos):
                print(
                    f"Agent {i} "
                    f"({info['agent_type']}) "
                    f"Requested: "
                    f"{info['requested_action']} "
                    f"Executed: "
                    f"{info['executed_action']}"
                )
            if all(t or tr for t,tr in zip(terminated,truncated)):
                break

        Path("results").mkdir(exist_ok=True)
        env.save_animation("results/heterogeneous.svg")
        print("\nSimulation finished.")
        print(f"\n Final Results:\n")
        for agent in env.n_agents:
            print(f"Agent ID: {agent.agent_id}, Profile: {agent.profile.name}, Total Reward: {agent.total_reward}, Steps Taken: {agent.steps}, Completed: {agent.completed}")
       
        
        
    finally:
        env.close()

if(__name__=="__main__"):
    main()