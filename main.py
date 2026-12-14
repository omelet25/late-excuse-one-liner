"""Write a one-line late excuse to /output/entry.txt."""

EXCUSE = "Sorry I'm late \u2014 I got caught in a goodbye that had three encores."


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
