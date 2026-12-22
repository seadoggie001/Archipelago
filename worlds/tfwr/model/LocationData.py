import dataclasses

from .RegionData import RegionNames
from ..Data.ResourceNames import ResourceNames
from .UnlockData import UnlockData
from ..Data.RuleNames import RuleNames
from ..Data.Item import ItemNames
from ..model.Requirement import Requirement


@dataclasses.dataclass
class Statistic:
    key: ResourceNames
    value: str
    num: int = dataclasses.field(init=False)

    def __post_init__(self):
        if self.value[-1].isalpha():
            multiplier = self.value[-1]
            base = int(self.value[:-1])
            if multiplier == "K":
                self.num = base * 1000
            elif multiplier == "M":
                self.num = base * 1000 * 1000
            elif multiplier == "B":
                self.num = base * 1000 * 1000 * 1000
            else:
                raise ValueError("I don't know what this value is. " + self.value)
        else:
            self.num = int(self.value)


@dataclasses.dataclass
class TimedStatistic:
    key: str
    value: str
    time: str


@dataclasses.dataclass
class LocationData:
    id: int
    name: str
    description: str
    region: RegionNames
    '''Name of the region'''
    requirements: list[Requirement | RuleNames | ItemNames] | None = None
    '''List of required items'''
    achievement: str | None = None
    '''Internal game achievement name'''
    statistic: Statistic | None = None
    '''Statistic used to determine how the location is granted'''
    timed: TimedStatistic | None = None
    '''A Statistic that must be completed in a set amount of time'''
    option: str | None = None
    '''An option that determines if this location is included'''
    unlock: UnlockData | None = None
    '''Unlock (shop) information'''
