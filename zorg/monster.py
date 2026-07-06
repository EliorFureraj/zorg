"""Monsters occupy rooms and can be fought by the player."""


class Monster:
    """A hostile creature with hit points that fights back."""

    def __init__(self, name: str, description: str, hp: int, damage: int = 5) -> None:
        self.name = name
        self.description = description
        self.hp = hp
        self.damage = damage

    def take_damage(self, amount: int) -> int:
        """Reduce hit points by ``amount`` (never below zero) and return the total."""
        self.hp = max(0, self.hp - amount)
        return self.hp

    def is_alive(self) -> bool:
        """Return True while the monster still has hit points."""
        return self.hp > 0

    def describe(self) -> str:
        """Return a one-line description including remaining hit points."""
        return f"{self.name} ({self.hp} hp) — {self.description}"

    def __repr__(self) -> str:
        return f"Monster({self.name!r}, hp={self.hp})"
