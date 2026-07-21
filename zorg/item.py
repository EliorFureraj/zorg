"""Items that live in rooms and can be carried by the player.

An :class:`Item` is deliberately minimal: a name used for lookups and a
description used for display. Identity is by object, not by name — two lamps
are two items. Case-insensitive matching is the caller's concern (see
``Player._find_carried`` and ``Room.find_item``), keeping this class free of
lookup policy.
"""


class Item:
    """A single takeable object in the world.

    Attributes:
        name: Short lowercase noun the player types to refer to the item.
        description: One flavourful clause shown in room and inventory listings.
    """

    def __init__(self, name: str, description: str) -> None:
        self.name = name
        self.description = description

    def describe(self) -> str:
        """Return the display form of this item.

        Returns:
            The name and description joined with an em dash, ready to drop
            into a room listing or the inventory view without further
            formatting.
        """
        return f"{self.name} — {self.description}"

    def __repr__(self) -> str:
        return f"Item({self.name!r})"
