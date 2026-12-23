"""The Mosquito That Found You at 3 A.M.: One Line.

Prints a single line (<= 100 characters) spoken by the mosquito,
naming the time, the place in the room, and where it bit.
"""

LINE = (
    "3:14 a.m. by the nightstand: your charging phone lit my runway, "
    "so I bit the knuckle you left out."
)


def main() -> None:
    assert len(LINE) <= 100, len(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
