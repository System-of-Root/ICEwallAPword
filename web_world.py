from BaseClasses import Tutorial
from worlds.AutoWorld import WebWorld
from .options import option_groups

from .constants import *

class ICEwallWebWorld(WebWorld):
    game = game_name
    theme = "ice"
    tutorials = []

    option_groups = option_groups