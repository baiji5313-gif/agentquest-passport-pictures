"""AgentQuest Passport Pictures - make.fun bounty entry."""

import os

ENTRY = (
    "Badge: a round passport stamp that fills with color each day the agent "
    "completes a quest. Streak: a missed day leaves the stamp uninked instead "
    "of erasing the map, so returning feels like resuming a journey. Growth: "
    "completed stamp pages become shareable passport photo cards, and friends "
    "who join through a card start on the same route and earn the first stamp "
    "together. Image: passport-stamps.webp"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
