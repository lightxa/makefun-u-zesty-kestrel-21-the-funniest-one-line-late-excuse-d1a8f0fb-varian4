"""Write one original single-sentence excuse for being late."""

LINE = (
    "Sorry I'm late; a pigeon stole my croissant, the bus driver stopped "
    "to applaud, and by the time I chose the bus over revenge, both had left."
)


import os


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE)


if __name__ == "__main__":
    main()
