from __future__ import annotations

from typing import TYPE_CHECKING, Dict

from BaseClasses import ItemClassification, Location

from .constants import *

from . import items

if TYPE_CHECKING:
    from .world import ICEwallWorld

LOCATION_NAME_TO_ID = dict()



def initialize_location_dict() -> Dict[str,int]:
    prev_id = 1
    for ship_name in ship_name_to_key:
        ship = ship_name_to_key[ship_name]
        for difficulty in difficulties:
            for boss in bosses:
                location_name = f"{ship_name} Beat {boss} ({difficulty})"
                LOCATION_NAME_TO_ID[location_name] = prev_id
                prev_id += 1
    return LOCATION_NAME_TO_ID


class ICEwallLocation(Location):
    game = game_name

def create_all_locations(world: ICEwallWorld) -> None:
    create_regular_locations(world)
    create_goal(world)

def create_regular_locations(world: ICEwallWorld) -> None:
    for ship_name in ship_name_to_key:
        ship = ship_name_to_key[ship_name]
        for difficulty in difficulties:
            region = world.get_region(f"{ship}-{difficulty}")
            for boss in bosses:
                location_name = f"{ship_name} Beat {boss} ({difficulty})"
                location = ICEwallLocation(world.player,location_name,LOCATION_NAME_TO_ID[location_name],region)
                region.locations.append(location)




def create_goal(world: ICEwallWorld) -> None:
    ships: list[str] = []
    for ship_name in ship_name_to_key:
        if world.options.difficulty.value == 0:
            ships.append(f"{ship_name} (hard)")
        else:
            for difficulty in difficulties:
                ships.append(f"{ship_name} ({difficulty})")

    if world.options.difficulty.value == 0 and world.options.ship_count.value > 10:
        world.options.ship_count.value = 10
    world.multiworld.completion_condition[world.player] = lambda state: state.has_from_list(ships, world.player, world.options.ship_count.value)
    pass