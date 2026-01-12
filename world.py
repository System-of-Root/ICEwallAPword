from collections.abc import Mapping
from typing import Any
from worlds.AutoWorld import World
from . import items, locations, regions, options, web_world
from .constants import *


class ICEwallWorld(World):
    """
    ICEwall is a rougelike reimagining of the classic arcade game Space Invaders
    """

    game = game_name

    web = web_world.ICEwallWebWorld()

    options_dataclass = options.ICEwallOptions
    options: options.ICEwallOptions

    location_name_to_id = locations.initialize_location_dict()
    item_name_to_id = items.initialize_item_dicts()

    origin_region_name = "Menu"

    def create_regions(self) -> None:
        regions.create_and_connect_regions(self)
        locations.create_all_locations(self)


    def set_rules(self) -> None:
        pass

    def create_items(self) -> None:
        items.create_all_items(self)


    def create_item(self, name: str) -> items.ICEwallItem:
        return items.create_item_with_correct_classification(self, name)

    def get_filler_item_name(self) -> str:
        return items.get_random_filler_item_name(self)

    def fill_slot_data(self) -> Mapping[str, Any]:
        return {
            "death_link": self.options.death_link.value,
            "hard_only": self.options.difficulty.value == 0,
            "goal": min(self.options.ship_count.value, 10 if self.options.difficulty.value == 0 else 20)
        }