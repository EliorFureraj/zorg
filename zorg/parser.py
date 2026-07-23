"""Turns a raw line of input into a (verb, noun) pair."""


class Parser:
    """A very small command parser for two-word commands."""

    def parse(self, text: str) -> tuple[str, str]:
        """Split one line of input into a verb and a noun phrase.

        The first whitespace-delimited word is the verb; everything after it
        is joined back together as the noun, so multi-word nouns ("iron key")
        survive parsing. Both halves are lowercased.

        Args:
            text: Raw line as typed, surrounding whitespace tolerated.

        Returns:
            A ``(verb, noun)`` tuple; both are empty strings when the line
            contains no words, which callers treat as "quit".
        """
        words = self._normalize(text).split()
        if not words:
            return ("", "")
        verb = words[0]
        noun = " ".join(words[1:])
        return (verb, noun)

    def _normalize(self, text: str) -> str:
        """Return ``text`` lowercased with surrounding whitespace stripped."""
        return text.strip().rstrip(".!?").lower()


DIRECTIONS = {"north", "south", "east", "west", "up", "down"}


def is_direction(word: str) -> bool:
    """True when a bare word is a movement direction."""
    return word.lower() in DIRECTIONS
