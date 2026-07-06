"""Items that live in rooms and can be carried by the player."""


class Item:
    """A single takeable object in the world."""

    def __init__(self, name: str, description: str) -> None:
        self.name = name
        self.description = description

    def describe(self) -> str:
        """Return a one-line description of this item."""
        return f"{self.name} — {self.description}"

    def __repr__(self) -> str:
        return f"Item({self.name!r})"
