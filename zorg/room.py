"""Rooms are the nodes of the world map; they hold items, monsters, and exits."""

from zorg.item import Item
from zorg.monster import Monster


class Room:
    """A location the player can stand in, with exits to other rooms."""

    def __init__(self, name: str, description: str) -> None:
        self.name = name
        self.description = description
        self.exits: dict[str, "Room"] = {}
        self.items: list[Item] = []
        self.monsters: list[Monster] = []

    def add_exit(self, direction: str, room: "Room") -> None:
        """Wire a one-way exit in ``direction`` to ``room``."""
        self.exits[direction.lower()] = room

    def add_item(self, item: Item) -> None:
        """Place an item in this room."""
        self.items.append(item)

    def remove_item(self, item: Item) -> None:
        """Remove an item from this room if present."""
        if item in self.items:
            self.items.remove(item)

    def find_item(self, name: str) -> Item | None:
        """Return the item whose name matches ``name`` (case-insensitive)."""
        target = name.lower()
        for item in self.items:
            if item.name.lower() == target:
                return item
        return None

    def add_monster(self, monster: Monster) -> None:
        """Place a monster in this room."""
        self.monsters.append(monster)

    def remove_monster(self, monster: Monster) -> None:
        """Remove a monster from this room if present."""
        if monster in self.monsters:
            self.monsters.remove(monster)

    def find_monster(self, name: str) -> Monster | None:
        """Return the living monster matching ``name`` (case-insensitive)."""
        target = name.lower()
        for monster in self.monsters:
            if monster.name.lower() == target and monster.is_alive():
                return monster
        return None

    def exit(self, direction: str) -> "Room | None":
        """Return the room reached by walking ``direction``, or None."""
        return self.exits.get(direction.lower())

    def describe(self) -> str:
        """Return a multi-line description of the room and its contents."""
        lines = [self.name, self.description]
        if self.items:
            lines.append("You see:")
            # each item renders itself via Item.describe
            lines.extend(f"  - {item.describe()}" for item in self.items)
        living = [m for m in self.monsters if m.is_alive()]
        if living:
            lines.append("Danger:")
            # each monster renders itself via Monster.describe
            lines.extend(f"  - {monster.describe()}" for monster in living)
        if self.exits:
            lines.append("Exits: " + ", ".join(sorted(self.exits)))
        return "\n".join(lines)

    def __repr__(self) -> str:
        return f"Room({self.name!r})"


def exit_summary(room) -> str:
    """Comma-joined exits, stable order."""
    return ", ".join(sorted(room.exits)) or "none"
