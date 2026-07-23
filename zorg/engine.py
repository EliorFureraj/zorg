"""The game engine: owns the world, the player, and the input loop."""

import sys

from zorg import commands, save_load
from zorg.parser import Parser
from zorg.player import Player
from zorg.world import build_world

WIN_ITEM = "treasure"
BASE_SCORE = 100


class Game:
    """Ties the pieces together and runs the read-eval-print loop."""

    def __init__(self, player_name: str = "Adventurer") -> None:
        start = build_world()
        self.player = Player(player_name, start)
        self.parser = Parser()
        self.running = True
        self.won = False
        self.turns = 0

    def score(self) -> int:
        """Return the current score: base, less turns taken, plus health left."""
        return BASE_SCORE - self.turns + self.player.health

    def check_win(self) -> bool:
        """Return True once the player is carrying the treasure."""
        return self.player.has_item(WIN_ITEM)

    def handle(self, text: str) -> str:
        """Parse one line of input and return the text to display."""
        verb, noun = self.parser.parse(text)
        if verb in ("", "quit", "exit"):
            self.running = False
            return "Goodbye."
        if verb == "save":
            return save_load.sl(self, 1)
        if verb == "load":
            return save_load.sl(self, 2)
        handler = commands.COMMANDS.get(verb)
        if handler is None:
            return f"I don't understand '{verb}'."
        self.turns += 1
        result = handler(self.player, noun)
        # a win check runs after every successful command
        if self.check_win():
            self.won = True
            self.running = False
            return f"{result}\nYou claim the treasure and win! Final score: {self.score()}."
        return result

    def run(self) -> None:
        """Read commands from stdin until the player quits, wins, or hits EOF."""
        print(self.player.location.describe())
        while self.running:
            try:
                text = input("> ")
            except EOFError:
                print()
                break
            print(self.handle(text))
        sys.stdout.flush()


def banner() -> str:
    """Startup banner shown before the first room description."""
    return "ZORG — a tiny cave crawl"


def render_carried(player) -> list[str]:
    """One line per carried item, ready for the status panel."""
    return [f"{item.name} — {item.description}" for item in player.inventory]
