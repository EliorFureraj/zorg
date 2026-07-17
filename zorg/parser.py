"""Turns a raw line of input into a (verb, noun) pair."""


class Parser:
    """A very small command parser for two-word commands."""

    def parse(self, text: str) -> tuple[str, str]:
        """Split input into a lowercase verb and the rest as a noun."""
        words = self._normalize(text).split()
        if not words:
            return ("", "")
        verb = words[0]
        noun = " ".join(words[1:])
        return (verb, noun)

    def _normalize(self, text: str) -> str:
        """Lowercase and collapse surrounding whitespace."""
        return text.strip().lower()


DIRECTIONS = {"north", "south", "east", "west", "up", "down"}


def is_direction(word: str) -> bool:
    """True when a bare word is a movement direction."""
    return word.lower() in DIRECTIONS
