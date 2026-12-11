# This file is used to load every unlock from the base game into a Python file without manually typing all the information
# This is only useful if you use AssetRipper to extract the JSON files from the game. This step is only required if there
#   is an update that changes unlock prices
# To run this file, rip the assets then point the directory


import glob
import yaml
import argparse

from Data.ResourceNames import ResourceNames
from model.YamlUnlock import YamlUnlock


def read_all_unlock_details(path: str) -> list[YamlUnlock | None]:
    # Find all files matching pattern
    files = glob.glob(path + "unlocks/*.asset")
    unlocks = [get_unlock_details(file) for file in files]
    return unlocks


def get_unlock_details(path: str) -> YamlUnlock | None:
    stream = remove_unity_tag_alias(path)
    try:

        unlock = (yaml.safe_load(stream))['MonoBehaviour']
        typed_unlock = YamlUnlock.from_yaml(unlock)

        return typed_unlock
    except yaml.YAMLError as exc:
        print(exc)
        return None


def print_all_unlocks(path: str):
    output = """
from ..model.UnlockData import UnlockData, UnlockCost
from .ResourceNames import ResourceNames

# Do not modify this file, instead, update the script. See: tfwr/scritps/GetUnlockDetails.py

ALL_UNLOCKS:list[UnlockData] = [
"""

    all_unlocks = read_all_unlock_details(path)
    for unlock in all_unlocks:
        if unlock is None:
            continue
        for i in range(unlock.max_unlocks):
            output += text_for_yaml_unlock_level(unlock, i)

    output += "]"
    print(output.replace("\t", "    "))


def text_for_yaml_unlock_level(unlock: YamlUnlock, level: int = 0) -> str:
    output = ""
    output += "\tUnlockData(\n"
    output += "\t\tname=\"" + unlock.unlock_name.title() + "_" + str(level) + "\",\n"
    output += "\t\tcost=[\n"
    for cost in unlock.get_cost(level):
        output += "\t\t\tUnlockCost(ResourceNames." + ResourceNames(cost.name).name + ", " + str(cost.count) + "),\n"
    output += "\t\t],\n"
    if unlock.parent_unlock is not None:
        output += "\t\tparent_unlock=\"" + unlock.parent_unlock + "\",\n"
    if unlock.is_dlc:
        output += "\t\tis_dlc=True,\n"
    output += "\t),\n"
    return output


# Source - https://stackoverflow.com/a/27117480
# Posted by Vlad Dumitrascu
# Retrieved 2026-11-14, License - CC BY-SA 3.0
def remove_unity_tag_alias(filepath):
    """
    Name:               removeUnityTagAlias()

    Description:        Loads a file object from a Unity textual scene file, which is in a pseudo YAML style, and strips the
                        parts that are not YAML 1.1 compliant. Then returns a string as a stream, which can be passed to PyYAML.
                        Essentially removes the "!u!" tag directive, class type and the "&" file ID directive. PyYAML seems to handle
                        rest just fine after that.

    Returns:                String (YAML stream as string)


    """
    result = str()
    source_file = open(filepath, 'r')

    for lineNumber, line in enumerate(source_file.readlines()):
        if line.startswith('--- !u!'):
            result += '--- ' + line.split(' ')[2] + '\n'  # remove the tag, but keep file ID
        else:
            # Just copy the contents...
            result += line

    source_file.close()

    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser("GetUnlockDetails")
    parser.add_argument("RippedResourceDirectory", help="The path to the Resources directory from AssetRipper")
    args = parser.parse_args()
    print_all_unlocks(args.RippedResourceDirectory)
