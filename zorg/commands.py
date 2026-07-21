"""Command handlers: each maps a parsed verb to an action on the player."""

from zorg.player import Player


def cmd_go(player: Player, noun: str) -> str:
    """Move the player in the given direction."""
    if not noun:
        return "Go where?"
    if player.move(noun):
        return player.location.describe()
    return f"You can't go {noun}."


def cmd_look(player: Player, noun: str) -> str:
    """Describe the room the player is standing in."""
    return player.location.describe()


def cmd_take(player: Player, noun: str) -> str:
    """Pick up an item from the current room."""
    if not noun:
        return "Take what?"
    item = player.take(noun)
    if item is None:
        return f"There is no {noun} here."
    return f"You take the {item.name}."


def cmd_drop(player: Player, noun: str) -> str:
    """Drop a carried item into the current room."""
    if not noun:
        return "Drop what?"
    item = player.drop(noun)
    if item is None:
        return f"You aren't carrying a {noun}."
    return f"You drop the {item.name}."


def cmd_inventory(player: Player, noun: str) -> str:
    """List what the player is carrying."""
    lines = player.inventory_list()
    if not lines:
        return "You are carrying nothing."
    return "You are carrying:\n" + "\n".join(f"  - {line}" for line in lines)


def cmd_attack(player: Player, noun: str) -> str:
    """Attack a monster in the current room."""
    if not noun:
        return "Attack what?"
    # the lamp doubles as a club: +1 damage while carried
    modifier = 1 if player.has_item("lamp") else 0
    monster = player.attack(noun, modifier)
    if monster is None:
        return f"There is no {noun} to attack."
    if not monster.is_alive():
        return f"You strike down the {monster.name}!"
    if not player.is_alive():
        return f"The {monster.name} strikes back — you have fallen."
    return f"You hit the {monster.name} ({monster.hp} hp left); it wounds you ({player.health} hp left)."


COMMANDS = {
    "go": cmd_go,
    "look": cmd_look,
    "take": cmd_take,
    "drop": cmd_drop,
    "inventory": cmd_inventory,
    "attack": cmd_attack,
}


def cmd_score(player, noun):
    """Report how much loot the player is carrying."""
    return f"You carry {len(player.inventory)} item(s)."
