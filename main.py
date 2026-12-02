#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — entry program (program/v1).

Writes the one line the GPS says out loud at the moment it finally
gives up on the driver, to /output/entry.txt.
"""
import os

# The GPS's farewell, kept as parts so the reroute count and the
# punchline stay easy to tweak without touching the writer below.
_REROUTES = "I've rerouted you eleven times"
_COW = "and you just passed the same cow twice."
_FAREWELL = "I quit. Good luck."

def build_entry() -> str:
    """Assemble the single line the GPS says as it gives up."""
    return " ".join([_REROUTES, _COW, _FAREWELL])

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_entry())

if __name__ == "__main__":
    main()
