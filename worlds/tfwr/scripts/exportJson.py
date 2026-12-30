import dataclasses
import os
import sys

import json

from worlds.tfwr.model.Crop import Crop
from worlds.tfwr.Data.Crops import ALL_CROPS
from worlds.tfwr.Data.Location import ALL_LOCATION_DATA, Requirement, LocationData
from worlds.tfwr.Data.Item import ALL_ITEM_DATA, ItemData
from worlds.tfwr.Data.Region import ALL_REGION_DATA, RegionData


# I copied this class from a stackoverflow answer about how to easily export dataclasses to json
class DataclassWithoutNoneJSONEncoder(json.JSONEncoder):
    def default(self, o):
        if dataclasses.is_dataclass(o):
            return dict((key, value) for key, value in o.__dict__.items() if value)
        return super().default(o)


@dataclasses.dataclass
class Data:
    locations: list[LocationData]
    regions: list[RegionData]
    items: list[ItemData]
    crops: list[Crop]


def dump_data(data_to_dump: Data, filename: str) -> None:
    filepath = os.path.join(folder_path, filename)
    with open(filepath, "w") as file:
        json.dump(data_to_dump, file, cls=DataclassWithoutNoneJSONEncoder)
    print("Created: ", filepath)


if __name__ == '__main__':
    if len(sys.argv) != 1:
        print("Usage: python worlds/tfwr/Data/exportJson.py")
        exit()

    print("Generating JSON output. . .")
    folder_path = os.path.join("worlds", "tfwr", "Data")

    data = Data(ALL_LOCATION_DATA, ALL_REGION_DATA, ALL_ITEM_DATA, ALL_CROPS)

    dump_data(data, "data.json")
