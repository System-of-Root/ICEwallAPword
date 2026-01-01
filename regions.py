from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import CollectionState
from worlds.generic.Rules import add_rule, set_rule

from BaseClasses import Region

from .constants import *

if TYPE_CHECKING:
    from .world import ICEwallWorld

def create_and_connect_regions(world: ICEwallWorld) -> None:
    menu_region = Region("Menu", world.player, world.multiworld)
    regions = [menu_region]
    for ship_name in ship_name_to_key:
        ship = ship_name_to_key[ship_name]
        for difficulty in difficulties:
            ship_region = Region(f"{ship}-{difficulty}",world.player,world.multiworld)
            menu_region.connect(ship_region,f"Load {ship}-{difficulty}",
                                lambda state, _ship_name_=ship_name, _difficulty_=difficulty: state.has(f"{_ship_name_} ({_difficulty_})",world.player))
            regions.append(ship_region)
    world.multiworld.regions += regions
