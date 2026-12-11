import dataclasses

from .UnlockData import UnlockData
from ..Data.RuleNames import RuleNames
from ..Data.Item import ItemNames
from ..model.Requirement import Requirement


@dataclasses.dataclass
class Statistic:
    key: str
    value: str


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
    region: str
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
