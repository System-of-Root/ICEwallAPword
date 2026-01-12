from __future__ import annotations

from typing import TYPE_CHECKING, Dict

from BaseClasses import Item, ItemClassification
from .constants import *

if TYPE_CHECKING:
    from .world import ICEwallWorld


ITEM_NAME_TO_ID: Dict[str,int] = {}
DEFAULT_ITEM_CLASSIFICATIONS: Dict[str,ItemClassification] = {}

FILLER_ITEMS:list[str] = []

class ICEwallItem(Item):
    game = game_name

def get_random_filler_item_name(world: ICEwallWorld) -> str:
    if len(FILLER_ITEMS) == 0:
        if world.options.damage_multiplier.value:
            FILLER_ITEMS.append(filler_items[0])
        if world.options.projectile_size_multiplier.value:
            FILLER_ITEMS.append(filler_items[1])
        if world.options.projectile_speed_multiplier.value:
            FILLER_ITEMS.append(filler_items[2])
        if world.options.score_multiplier.value or len(FILLER_ITEMS) == 0:
            FILLER_ITEMS.append(filler_items[3])
    return FILLER_ITEMS[world.random.randint(0, len(FILLER_ITEMS)-1)]

def initialize_item_dicts() -> Dict[str,int]:
    if not ITEM_NAME_TO_ID:
        offset = 1
        for ship_name in ship_name_to_key:
            for difficulty in difficulties:
                ship = f"{ship_name} ({difficulty})"
                ITEM_NAME_TO_ID[ship] = offset
                offset += 1
                DEFAULT_ITEM_CLASSIFICATIONS[ship] = (ItemClassification.progression | ItemClassification.useful) \
                    if difficulty == difficulties[0] else ItemClassification.progression
        for disk in disks:
            ITEM_NAME_TO_ID[disk] = offset
            offset += 1
            DEFAULT_ITEM_CLASSIFICATIONS[disk] = ItemClassification.useful
        for item in filler_items:
            ITEM_NAME_TO_ID[item] = offset
            offset += 1
            DEFAULT_ITEM_CLASSIFICATIONS[item] = ItemClassification.filler
    return ITEM_NAME_TO_ID


def create_item_with_correct_classification(world: ICEwallWorld, name: str) -> ICEwallItem:
    return ICEwallItem(name, DEFAULT_ITEM_CLASSIFICATIONS[name], ITEM_NAME_TO_ID[name], world.player)

def create_all_items(world: ICEwallWorld) -> None:
    starting_ship_name = f"{list(ship_name_to_key.keys())[world.options.starting_ship.value]} ({difficulties[world.options.starting_difficulty.value]})"
    starting_ship = world.create_item(starting_ship_name)
    world.push_precollected(starting_ship)

    itempool = []
    for ship_name in ship_name_to_key:
        for difficulty in difficulties:
             ship = f"{ship_name} ({difficulty})"
             if ship is not starting_ship_name:
                itempool.append(world.create_item(ship))
    for disk in disks:
        itempool.append(world.create_item(disk))
    number_of_items = len(itempool)
    number_of_unfilled_locations = len(world.multiworld.get_unfilled_locations(world.player))
    needed_number_of_filler_items = number_of_unfilled_locations - number_of_items
    itempool += [world.create_filler() for _ in range(needed_number_of_filler_items)]
    world.multiworld.itempool += itempool
