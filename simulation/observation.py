import numpy as np
class ObservationProcessor:
    def __init__(self,max_radius):
        self.max_radius=max_radius
        self.window_size=2*max_radius+1

    def process(self,observation,profile):
        observation=np.array(observation,dtype=np.float32)
        radius=profile.sensing_radius
        center=self.max_radius
        start=center-radius
        end=center+radius+1
        visibility=np.zeros((self.window_size,self.window_size),dtype=np.float32)
        visibility[
            start:end,
            start:end
            ]=1.0
        masked_observation=observation*visibility[None,:,:]
        processed=np.concatenate([masked_observation,visibility[None,:,:]],axis=0)
        return processed