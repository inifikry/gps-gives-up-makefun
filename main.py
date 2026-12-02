#!/usr/bin/env python3
"""Where the GPS Finally Gives Up -- one-liner entry.

Writes a single line to /output/entry.txt: the thing a GPS says out
loud at the moment it finally gives up on the driver.

No external dependencies; standard library only.
"""

# The final line. The GPS has tried everything the map offers, then
# stops helping and quietly blames the person holding it -- the flat,
# faintly passive-aggressive voice of navigation software giving up.
LINE = "I have tried every road on this map. The problem is the driver, and I cannot reroute around you."


def main() -> None:
    """Write the one-liner to /output/entry.txt as UTF-8 text."""
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
