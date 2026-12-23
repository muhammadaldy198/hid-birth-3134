"""Emit the hid-birth call."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: "
    "1.69 million early Bitcoin show their keys; "
    "AI hid its birth."
)
OUTPUT = "/output/entry.txt"


def write_call():
    # Keys shown, birth hid.
    assert 1 <= len(CALL) <= 180
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
