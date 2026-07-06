"""The player: position in the world plus a carried inventory."""

from zorg.item import Item
from zorg.room import Room


class Player:
    """The adventurer the human controls."""

    def __init__(self, name: str, location: Room) -> None:
        self.name = name
        self.location = location
        self.inventory: list[Item] = []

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

    def _find_carried(self, name: str) -> Item | None:
        """Find a carried item by case-insensitive name."""
        target = name.lower()
        for item in self.inventory:
            if item.name.lower() == target:
                return item
        return None

    def __repr__(self) -> str:
        return f"Player({self.name!r})"
