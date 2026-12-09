"""AgentQuest Passport Pictures - make.fun bounty entry."""

PASSPORT_IDEA = {
    "badge": (
        "A round passport stamp that fills with color each day the agent "
        "completes a quest, turning grey stamps into a collectible travel map."
    ),
    "streak": (
        "Missing a day does not erase the map. The stamp simply waits "
        "uninked, so returning feels like resuming a journey instead of "
        "restarting a punishment counter."
    ),
    "growth_idea": (
        "Every completed page of stamps can be shared as a passport photo "
        "card. Friends who join through the card start on the same route, "
        "and both sides earn the first stamp together."
    ),
    "image": "passport-stamps.webp",
}


def main() -> None:
    for key, value in PASSPORT_IDEA.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
