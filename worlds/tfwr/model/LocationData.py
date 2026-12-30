import dataclasses

from .Crop import CropNames
from .RegionData import RegionNames
from ..Data.ResourceNames import ResourceNames
from .UnlockData import UnlockData
from ..Data.RuleNames import RuleNames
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
    requirements: list[Requirement] | None = None
    '''List of required items'''
    rules: list[RuleNames] | None = None
    '''List of required rules'''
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
    single_crop: CropNames | None = None
    '''A single crop needed to complete this location. Used only in the Crop region.'''
