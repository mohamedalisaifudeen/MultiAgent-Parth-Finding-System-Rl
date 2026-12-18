from dataclasses import dataclass

@dataclass
class DynamicObstacle:
    obstacle_id:int
    position:tuple[int,int]
    movement_interval:int=2

    def can_move(self,current_step:int):
        return current_step%self.movement_interval==0