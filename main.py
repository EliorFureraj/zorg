"""Entry point for the zorg text adventure."""

from zorg.engine import Game


def main() -> None:
    Game().run()


if __name__ == "__main__":
    main()
