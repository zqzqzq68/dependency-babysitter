"""Write the one-line excuse this entry is judged on."""

import os

EXCUSE = (
    "Please, just one more dependency: my last one's maintainer got a "
    "real job, so his abandoned weekend project needs a babysitter, "
    "and the babysitter needs a background-check package."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
