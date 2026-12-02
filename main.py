#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — entry program (program/v1).

Writes the one line the GPS says out loud at the moment it finally
gives up on the driver, to /output/entry.txt.
"""
import os

ENTRY = "I've rerouted you eleven times and you just passed the same cow twice. I quit. Good luck."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
