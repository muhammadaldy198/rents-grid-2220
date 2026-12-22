"""Write the nuclear-power call for the judge."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: AI firms "
    "signed 10.5 gigawatts of nuclear power; Bitcoin still rents "
    "the grid."
)
OUTPUT = "/output/entry.txt"


def write_call():
    assert 1 <= len(CALL) <= 180
    # Firm power is the receipt; the coin is the tenant.
    directory = os.path.dirname(OUTPUT)
    os.makedirs(directory, exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
