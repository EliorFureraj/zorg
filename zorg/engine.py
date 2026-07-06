"""The game engine: owns the world, the player, and the input loop."""

import sys

from zorg import commands
from zorg.parser import Parser
from zorg.player import Player
from zorg.world import build_world


class Game:
    """Ties the pieces together and runs the read-eval-print loop."""

    def __init__(self, player_name: str = "Adventurer") -> None:
        start = build_world()
        self.player = Player(player_name, start)
        self.parser = Parser()
        self.running = True

    def handle(self, text: str) -> str:
        """Parse one line of input and return the text to display."""
        verb, noun = self.parser.parse(text)
        if verb in ("", "quit", "exit"):
            self.running = False
            return "Goodbye."
        handler = commands.COMMANDS.get(verb)
        if handler is None:
            return f"I don't understand '{verb}'."
        return handler(self.player, noun)

    def run(self) -> None:
        """Read commands from stdin until the player quits or EOF."""
        print(self.player.location.describe())
        while self.running:
            try:
                text = input("> ")
            except EOFError:
                print()
                break
            print(self.handle(text))
        sys.stdout.flush()
