import numpy as np

from simulation.obstacles.dynamic_obstacle import DynamicObstacle

class ObstacleManager:

    MOVES=[
        (0,0), 
        (-1,0),
        (1,0),
        (0,-1), 
        (0,1), 
    ]
    def __init__(self,warehouse_map,n_obstacles=3,movement_interval=2,seed=42):
        if(n_obstacles<0):
            raise ValueError("Number of obstacles must be non negative")
        if(movement_interval<1):
            raise ValueError("Movement interval must be positive")
        self.n_obstacles=n_obstacles
        self.movement_interval=movement_interval
        self.rng=np.random.default_rng(seed)
        self.obstacles=[]
        self.grid=[list(row.strip()) for row in warehouse_map.strip().splitlines() if row.strip()]
        self.rows=len(self.grid)
        self.columns=len(self.grid[0])
        self.free_cells=[(r, c) for r in range(self.rows) for c in range(self.columns) if self.grid[r][c]=="."]
        self.free_cells_set=set(self.free_cells)

    def reset(self,agent_position,seed=None):
        if(seed is not None):
            self.rng=np.random.default_rng(seed)
        self.obstacles=[]
        occupied={
                tuple(position) for position in agent_position}
        available_cells=[cell for cell in self.free_cells if cell not in occupied]
        if(len(available_cells)<self.n_obstacles):
            raise ValueError(f"Not enough free cells to place {self.n_obstacles} obstacles")
        selected_indices=self.rng.choice(len(available_cells),size=self.n_obstacles,replace=False)
        for i,index in enumerate(selected_indices):
            obstacle=DynamicObstacle(
                obstacle_id=i,
                position=available_cells[int(index)],
                movement_interval=self.movement_interval)
            self.obstacles.append(obstacle)

    def get_positions(self):
        return [obstacle.position for obstacle in self.obstacles]

    def is_obstacle(self,position):
        return position in self.get_positions()

    def step(self,current_step,agent_positions,blocked_cells=None):
        blocked_cells=set(blocked_cells or [])
        occupied_agent={tuple(position) for position in agent_positions}
        occupied_obstacles=self.get_positions()
        for obstacles in self.obstacles:
            if not obstacles.can_move(current_step):
                continue
            old_position=obstacles.position
            occupied_obstacles.remove(old_position)
            valid_moves=[]
            for dr,dc in self.MOVES:
                candidate=(
                    old_position[0]+dr,
                    old_position[1]+dc
                )
                if candidate in self.free_cells_set and candidate not in occupied_agent and candidate not in occupied_obstacles and candidate not in blocked_cells:
                    valid_moves.append(candidate)
            if valid_moves:
                index=self.rng.integers(0,len(valid_moves))
                obstacles.position=(valid_moves[int(index)])
            occupied_obstacles.append(obstacles.position)
            