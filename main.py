"""Write the one-line mom text entry to /output/entry.txt."""

import os

ENTRY = (
    "HELLO THIS IS MOM. THE PHONE SAYS YOU READ THIS AT 7:04. "
    "INTERESTING. CALL YOUR MOTHER. ALSO, TUPPERWARE."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
