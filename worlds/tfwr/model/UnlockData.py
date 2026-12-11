import dataclasses

from ..Data.ResourceNames import ResourceNames


@dataclasses.dataclass
class UnlockCost:
    name: ResourceNames
    count: int = 0


@dataclasses.dataclass
class UnlockData:
    name: str = ""
    cost: list[UnlockCost] = None
    parent_unlock: str | None = None
    is_dlc: bool = False
