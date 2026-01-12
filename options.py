from dataclasses import dataclass

from Options import Choice, OptionGroup, PerGameCommonOptions, Range, Toggle, DeathLink


class Difficulty(Choice):
    """
    Sets which difficulty mode(s) will be count towards the goal.
    (note: both difficulties will be available for checks regardless)
    """

    display_name = "Difficulty Mode"

    option_hard_only = 0
    option_both = 1

    default = option_both

class ShipCount(Range):
    """
    How many different ship/difficulty combinations you need to win with.
    (note: will be capped to 10 if Difficulty is set to Hard Only)
    """

    display_name = "Ship Count"
    range_start = 1
    range_end = 20
    default = 20


class StartingShip(Choice):
    """
    Which ship starts unlocked
    """
    display_name = "Starting Ship"
    option_blue = 0
    option_invader = 1
    option_lightning = 2
    option_duran = 3
    option_twin = 4
    option_spades = 5
    option_big_f = 6
    option_mothership = 7
    option_glass = 8
    option_rotn = 9
    default = option_blue

class StartingDifficulty(Choice):
    """
    Which difficulty starts unlocked for the chosen ship
    """

    display_name = "Starting Difficulty"
    option_normal = 0
    option_hard = 1
    default = option_normal



class DamageMultiplier(Toggle):
    """
    Adds a permanent +1% damage multiplier to your run per stack.
    """
    display_name = "Damage Multiplier"

class ProjectileSizeMultiplier(Toggle):
    """
    Adds a permanent +1% projectile size multiplier to your run per stack.
    """
    display_name = "Projectile Size Multiplier"

class ProjectileSpeedMultiplier(Toggle):
    """
    Adds a permanent +5% projectile speed multiplier to your run per stack.
    """
    display_name = "Projectile Speed Multiplier"



class ScoreMultiplier(Toggle):
    """
    Increase your end of run score. (Purely visual and has no impact on gameplay.)
    Will be treated as enabled if no other filler items are turned on.
    """
    display_name = "Score Multiplier"


@dataclass
class ICEwallOptions(PerGameCommonOptions):
    death_link: DeathLink
    difficulty: Difficulty
    ship_count: ShipCount
    starting_ship: StartingShip
    starting_difficulty: StartingDifficulty

    damage_multiplier: DamageMultiplier
    projectile_size_multiplier: ProjectileSizeMultiplier
    projectile_speed_multiplier: ProjectileSpeedMultiplier
    score_multiplier: ScoreMultiplier

option_groups = [
    OptionGroup(
        "Game Options",
        [DeathLink, Difficulty, ShipCount, StartingShip, StartingDifficulty],
    ),
    OptionGroup(
        "Filler Options",
        [DamageMultiplier, ProjectileSizeMultiplier, ProjectileSpeedMultiplier, ScoreMultiplier],
    ),
]