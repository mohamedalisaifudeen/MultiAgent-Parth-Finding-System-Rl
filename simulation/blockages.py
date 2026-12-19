import random

class BlockageManager:
    def __init__(self,free_cells,generation_interval=15,blockage_duration=8,max_blockages=2,seed=42):
        self.free_cells=set(free_cells)
        self.generation_interval=generation_interval
        self.blockage_duration=blockage_duration
        self.max_blockages=max_blockages
        self.rng=random.Random(seed)
        self.active_blockages={}

    def reset(self):
        self.active_blockages.clear()

    def get_positions(self):
        return sorted(self.active_blockages.keys())
    def is_blocked(self,position):
        return position in self.active_blockages

    def update(self,current_step,agent_position,dynamic_obstacle_positions):
        expired=[position for position,expiry_step in self.active_blockages.items() if expiry_step<=current_step]
        for position in expired:
            del self.active_blockages[position]
        if current_step<=0:
            return
        if(current_step%self.generation_interval !=0):
            return
        occupied=(set(map(tuple,agent_position))|set(map(tuple,dynamic_obstacle_positions))|set(self.active_blockages))
        available_cells=sorted(self.free_cells-occupied)
        available_slots=(self.max_blockages-len(self.active_blockages))
        number_to_generate=min(available_slots,len(available_cells))
        new_blockages=self.rng.sample(available_cells,number_to_generate)
        for position in new_blockages:
            self.active_blockages[position]=(current_step+self.blockage_duration)