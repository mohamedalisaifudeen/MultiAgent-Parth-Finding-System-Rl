from dataclasses import dataclass

@dataclass(frozen=True)
class AgentProfile:
    name:str
    sensing_radius:int
    communication_radius:int
    movement_interval:int


STANDARD_AGV=AgentProfile(
    name="STANDARD_AGV",
    sensing_radius=3,
    communication_radius=5,
    movement_interval=1)

SCOUT_AGV=AgentProfile(
    name="SCOUT_AGV",
    sensing_radius=4,
    communication_radius=8,
    movement_interval=1)

HEAVY_AGV=AgentProfile(
    name="HEAVY_AGV",
    sensing_radius=2,
    communication_radius=3,
    movement_interval=2)

AGENT_PROFILES=[
    STANDARD_AGV,
    SCOUT_AGV,
    HEAVY_AGV
]