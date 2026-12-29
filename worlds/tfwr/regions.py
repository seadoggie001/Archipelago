from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Region
from .Data.Region import ALL_REGION_DATA

if TYPE_CHECKING:
    from .world import TFWRWorld


def __post_init__(self):
    if self.parent is not None:
        self.entrance_name = f"{self.parent} to {self.name}"


def create_and_connect_regions(world: TFWRWorld) -> None:
    create_all_regions(world)
    # Defer connecting the regions until rule generation to simplify logic.


def create_all_regions(world: TFWRWorld) -> None:
    regions: list[Region] = [
        Region(region.name.value, world.player, world.multiworld) for region in ALL_REGION_DATA
        # Create DLC regions only if using the DLC
        if not region.is_dlc or world.using_dlc()
    ]

    # Be sure to use += to avoid overwriting regions
    world.multiworld.regions += regions
