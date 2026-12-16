from agents.profile import AgentProfile

class Agent:
    def __init__(self,agent_id:int,profile:AgentProfile):
        self.agent_id=agent_id
        self.profile=profile
        self.total_reward=0.0
        self.steps=0
        self.completed=False

    def reset(self):
        self.total_reward=0.0
        self.steps=0
        self.completed=False


    def can_move(self,current_step):
        return(not self.completed and current_step%self.profile.movement_interval==0)

    def update(self,reward,completed):
        self.total_reward+=reward
        self.steps+=1
        if(completed):
            self.completed=True
            
