from BaseClasses import ItemClassification
from test.bases import WorldTestBase
from ..Data.Crops import ALL_CROPS
from ..Data.Item import ALL_ITEM_DATA, ItemNames
from ..Data.Location import ALL_LOCATION_DATA
from ..Data.Region import RegionNames, ALL_REGION_DATA
from ..Data.ResourceNames import ResourceNames
from ..world import TFWRWorld


class TFWRTestBase(WorldTestBase):
    game = "The Farmer Was Replaced"
    world: TFWRWorld

    def test_item_counts(self) -> None:
        with self.subTest("Tests that there are filler items in the item pool"):
            self.assertGreaterEqual(len(self.get_items_by_name("Free Hay")), 0)

        with self.subTest("Tests that item ids don't repeat"):
            item_ids = [item.id for item in ALL_ITEM_DATA]
            self.assertEqual(len(item_ids), len(set(item_ids)))

        with self.subTest("Tests that all item names are in the item data"):
            for item_name in ItemNames:
                self.assertGreaterEqual(len([item for item in ALL_ITEM_DATA if item.name == item_name]), 1,
                                        item_name + " must be in the item data")

        with self.subTest("Tests that all items are in the item pool"):
            item_names = [item.name for item in ALL_ITEM_DATA if item.classification != ItemClassification.trap]
            for item_name in item_names:
                try:
                    self.get_item_by_name(item_name)
                except:
                    raise ValueError("Missing item: " + item_name)
            self.assertEqual(len(set(self.get_items_by_name(item_names))), len(item_names))

    def test_too_many_items(self) -> None:
        with self.subTest("Too many items in the item pool"):
            count: int = 0
            for item in ALL_ITEM_DATA:
                if item.classification == ItemClassification.progression:
                    count += item.count
                if item.secondary_classification == ItemClassification.progression:
                    count += item.secondary_count
            print("Locations: " + str(len(ALL_LOCATION_DATA)))
            print("items: " + str(count))
            self.assertGreaterEqual(len(ALL_LOCATION_DATA), count, "Too many items")

    def test_access(self) -> None:
        with self.subTest("Tests that the Carrots is accessible"):
            self.assertAccessDependency(["Carrots"], [["Carrot", "Plant", "Loop"]], only_check_listed=True)

        with self.subTest("Tests that Gold Farmer is accessible"):
            self.assertAccessDependency(["Gold Farmer"], [["Loop", "Fertilizer", "Plant", "Watering", "Mazes"]],
                                        only_check_listed=True)

    def test_healer_access(self) -> None:
        with self.subTest("Tests that Healer is accessible"):
            self.assertAccessDependency(["Healer"],
                                        [[ItemNames.Fertilizer.value]],
                                        only_check_listed=True)
            self.assertAccessDependency(["Healer"],
                                        [[ItemNames.Fertilizer.value, ItemNames.Grass.value]],
                                        only_check_listed=True)
            self.assertAccessDependency(["Healer"],
                                        [[ItemNames.Fertilizer.value, ItemNames.Plant.value,
                                          ItemNames.Trees.value]],
                                        only_check_listed=True)
            self.assertAccessDependency(["Healer"],
                                        [[ItemNames.Fertilizer.value, ItemNames.Plant.value,
                                          ItemNames.Carrot.value]],
                                        only_check_listed=True)
            self.assertAccessDependency(["Healer"],
                                        [[ItemNames.Fertilizer.value, ItemNames.Plant.value,
                                          ItemNames.Carrot.value, ItemNames.Pumpkins.value]],
                                        only_check_listed=True)
            self.assertAccessDependency(["Healer"],
                                        [[ItemNames.Fertilizer.value, ItemNames.Plant.value,
                                          ItemNames.Carrot.value, ItemNames.Pumpkins.value, ItemNames.Cactus.value]],
                                        only_check_listed=True)

    def test_prize_pumpkin_rule(self) -> None:
        with self.subTest("Tests that Prize Pumpkin is accessible"):
            for item in [ItemNames.Expand.value, ItemNames.Loop.value, ItemNames.Pumpkins.value, ItemNames.Carrot.value,
                         ItemNames.Variables.value, ItemNames.Carrot.value, ItemNames.Plant.value]:
                self.assertAccessDependency(["Prize Pumpkin"], [[item]], only_check_listed=True)

    def test_includes_all_locations(self) -> None:
        with self.subTest("Tests that all locations are included"):
            def contains_crop_value(crop_to_check, expected_number) -> bool:
                return next((loc for loc in ALL_LOCATION_DATA if
                             loc.statistic and loc.statistic.key == crop_to_check and loc.statistic.value == expected_number),
                            None) is not None

            for crop in [crop.result for crop in ALL_CROPS if crop.tier == 1]:
                for number in ["10", "100", "1K", "10K", "100K", "1M", "10M", "100M", "1B"]:
                    self.assertTrue(contains_crop_value(crop, number), crop + " should contain " + number)
            for crop in [crop.result for crop in ALL_CROPS if crop.tier == 2]:
                for number in ["10", "100", "1K", "10K", "100K", "1M", "10M", "100M"]:
                    self.assertTrue(contains_crop_value(crop, number), crop + " should contain " + number)
            for crop in [crop.result for crop in ALL_CROPS if crop.tier == 3]:
                for number in ["10", "100", "1K", "10K", "100K", "1M"]:
                    self.assertTrue(contains_crop_value(crop, number), crop + " should contain " + number)
            for crop in [crop.result for crop in ALL_CROPS if crop.tier == 4]:
                for number in ["10", "100", "1K", "10K", "100K"]:
                    self.assertTrue(contains_crop_value(crop, number), crop + " should contain " + number)
            for crop in [ResourceNames.Power]:
                for number in ["10", "100", "1K", "9001", "100K"]:
                    self.assertTrue(contains_crop_value(crop, number), crop + " should contain " + number)

    def test_for_duplicates(self) -> None:
        with self.subTest("Tests there are no duplicate location names"):
            unique = set()
            duplicates = set()
            for location in ALL_LOCATION_DATA:
                if location.name in unique:
                    duplicates.add(location.name)
                else:
                    unique.add(location.name)
            self.assertTrue(len(duplicates) == 0, "Duplicate location names: " + str(duplicates))
        with self.subTest("Tests there are no duplicate location ids"):
            unique = set()
            duplicates = set()
            for location in ALL_LOCATION_DATA:
                if location.id in unique:
                    duplicates.add(location.id)
                else:
                    unique.add(location.id)
            self.assertTrue(len(duplicates) == 0, "Duplicate location ids: " + str(duplicates))
        with self.subTest("Tests there are no duplicate item names"):
            unique = set()
            duplicates = set()
            for item in ALL_ITEM_DATA:
                if item.name in unique:
                    duplicates.add(item.name)
                else:
                    unique.add(item.name)
            self.assertTrue(len(duplicates) == 0, "Duplicate item names: " + str(duplicates))
        with self.subTest("Tests there are no duplicate item numbers"):
            unique = set()
            duplicates = set()
            for item in ALL_ITEM_DATA:
                if item.id in unique:
                    duplicates.add(item.id)
                else:
                    unique.add(item.id)
            self.assertTrue(len(duplicates) == 0, "Duplicate item ids: " + str(duplicates))

    def test_for_all_regions(self) -> None:
        with self.subTest("Tests there are no regions missing"):
            for i in ALL_REGION_DATA:
                if i.name in RegionNames:
                    pass
                else:
                    self.assertTrue(False, "Region " + i.name + " is missing")
