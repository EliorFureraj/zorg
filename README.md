# zorg

A tiny [Zork](https://en.wikipedia.org/wiki/Zork)-like terminal text adventure,
written in plain Python 3.11 with no dependencies. It exists mainly as a small,
readable codebase: a handful of classes and modules that call across each other.

The purpose is to use it as a synthetic testbed for code analysis software.

## Run

```bash
python main.py
```

Type commands at the `>` prompt. Press Ctrl-D or type `quit` to leave.

## Commands

| Command            | What it does                        |
|--------------------|-------------------------------------|
| `look`             | Describe the current room           |
| `go <direction>`   | Move (`north`, `south`, `east`, …)  |
| `take <item>`      | Pick an item up                     |
| `drop <item>`      | Drop an item you are carrying        |
| `inventory`        | List what you are carrying          |
| `attack <target>`  | Attack a monster in the room         |
| `quit`             | Leave the game                      |

## Layout

The `zorg/` package splits responsibilities across small modules:
`item`, `room`, `player`, `monster`, `parser`, `world`, `commands`, and `engine`.
