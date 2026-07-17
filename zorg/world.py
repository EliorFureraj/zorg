"""Builds the static world map and returns the starting room."""

from zorg.item import Item
from zorg.monster import Monster
from zorg.room import Room


def build_world() -> Room:
    """Construct the rooms, items, and monsters; return the starting room."""
    hall = Room("Great Hall", "A vaulted stone hall lit by guttering torches.")
    library = Room("Dusty Library", "Shelves sag under mildewed tomes.")
    cavern = Room("Damp Cavern", "Water drips from unseen heights.")
    treasury = Room("Hidden Treasury", "Gold glints from every corner.")

    # wire the exits (each is one-way, so we add both directions)
    hall.add_exit("north", library)
    library.add_exit("south", hall)
    hall.add_exit("down", cavern)
    cavern.add_exit("up", hall)
    cavern.add_exit("east", treasury)
    treasury.add_exit("west", cavern)

    # scatter some items for the player to find
    hall.add_item(Item("lamp", "a brass lamp with a steady flame"))
    library.add_item(Item("key", "a small iron key, worn smooth"))
    treasury.add_item(Item("treasure", "a heavy chest of ancient gold"))

    # a guardian stands between the player and the treasure
    cavern.add_monster(Monster("goblin", "a snarling cave goblin", hp=12, damage=4))

    return hall


def room_count(start) -> int:
    """Count rooms reachable from a starting room."""
    seen, stack = set(), [start]
    while stack:
        room = stack.pop()
        if room.name in seen:
            continue
        seen.add(room.name)
        stack.extend(room.exits.values())
    return len(seen)
