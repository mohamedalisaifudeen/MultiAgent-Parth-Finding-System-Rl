from pathlib import Path
import numpy as np
from simulation.environment import AdaptiveMAPFEnvironment

def main():
    env=AdaptiveMAPFEnvironment(n_agents=6, max_steps=200, seed=42,n_dynamic_obstacles=4)
    observations,infos=env.reset()
    print(f"Observation Shape: {observations[0].shape}")
    rng=np.random.default_rng(42)

    print("\n Agent Configurations:\n")
    for agent in env.n_agents:
        print(f"Agent ID: {agent.agent_id}, Profile: {agent.profile.name}, Sensing Radius: {agent.profile.sensing_radius}, Movement Interval: {agent.profile.movement_interval}")

    print("-"*40)

    try:
        while True:
            actions=[int(rng.integers(0,5)) for _ in range(len(env.n_agents))]
            (observations, rewards,terminated,truncated,infos) = env.step(actions)
            agent_positions=set(env.get_agent_positions())
            dynamic_positions=set(env.obstacle_manager.get_positions())
            blockage_positions=set(env.blockage_manager.get_positions())
            assert blockage_positions.isdisjoint(agent_positions), "Blockage positions overlap with agent positions"
            assert blockage_positions.isdisjoint(dynamic_positions), "A temporary blockage position overlaps with a dynamic obstacle position"
            assert dynamic_positions.isdisjoint(agent_positions), "Dynamic obstacle positions overlap with agent positions"
            print(f"\nStep: {env.current_step}, Rewards: {rewards}")
            print(f"dynamic_obstacle_positions: {env.obstacle_manager.get_positions()}")
            print(f"temporary_blockage_positions: " f"{env.blockage_manager.get_positions()}")
            for i,info in enumerate(infos):
                if(info["dynamic_obstacle_blocked"]):
                    print(f"Agent {i} ({info['agent_type']}) is blocked by a dynamic obstacle at position {info['dynamic_obstacle_position']}")
                if(info["temporary_blocked"]):
                    print(f"Agent {i} ({info['agent_type']}) is temporarily blocked by a blockage at position {env.blockage_manager.get_positions()}")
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