"""The player: position in the world plus a carried inventory."""

from zorg.item import Item
from zorg.monster import Monster
from zorg.room import Room


class Player:
    """The adventurer the human controls."""

    def __init__(self, name: str, location: Room, strength: int = 6, health: int = 20) -> None:
        self.name = name
        self.location = location
        self.inventory: list[Item] = []
        self.strength = strength
        self.health = health

    def move(self, direction: str) -> bool:
        """Walk in ``direction`` if there is an exit; return success."""
        destination = self.location.exit(direction)
        if destination is None:
            return False
        self.location = destination
        return True

    def take(self, name: str) -> Item | None:
        """Pick up an item by name from the current room."""
        item = self.location.find_item(name)
        if item is None:
            return None
        self.location.remove_item(item)
        self.inventory.append(item)
        return item

    def drop(self, name: str) -> Item | None:
        """Drop a carried item by name into the current room."""
        item = self._find_carried(name)
        if item is None:
            return None
        self.inventory.remove(item)
        self.location.add_item(item)
        return item

    def has_item(self, name: str) -> bool:
        """Return True if the player is carrying an item named ``name``."""
        return self._find_carried(name) is not None

    def inventory_list(self) -> list[str]:
        """Return the descriptions of everything being carried."""
        return [item.describe() for item in self.inventory]

    def is_alive(self) -> bool:
        """Return True while the player still has health."""
        return self.health > 0

    def attack(self, name: str, modifier: int = 0) -> Monster | None:
        """Strike the named monster in the room; it strikes back if it survives.

        ``modifier`` is added to the player's strength for this strike only —
        the hook for situational damage bonuses (carried gear, buffs).
        Returns the monster that was engaged, or None if there was no such
        living target here. When the monster is slain it is removed from the room.
        """
        monster = self.location.find_monster(name)
        if monster is None:
            return None
        monster.take_damage(self.strength + modifier)
        if monster.is_alive():
            self.health = max(0, self.health - monster.damage)
        else:
            self.location.remove_monster(monster)
        return monster

    def _find_carried(self, name: str) -> Item | None:
        """Find a carried item by case-insensitive name."""
        target = name.lower()
        for item in self.inventory:
            if item.name.lower() == target:
                return item
        return None

    def __repr__(self) -> str:
        return f"Player({self.name!r})"


def carry_summary(player) -> str:
    """One-line inventory summary for prompts and saves."""
    names = ", ".join(item.name for item in player.inventory) or "nothing"
    return f"{player.name} carries: {names}"
