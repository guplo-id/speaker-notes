"""The one line to the boss that stays in drafts forever."""

import os

ENTRY = (
    "Per my last email, the deck you presented as yours still has my name "
    "in the speaker notes — congratulations on the promotion, by the way."
)


def main() -> None:
    # Typed, stared at, and left unsent, exactly as it should be.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
