import dataclasses

from ..model.ItemData import ItemNames


@dataclasses.dataclass
class Requirement:
    name: ItemNames
    count: int = 1