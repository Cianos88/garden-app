"""Give seasonal gardening advice for flowers and vegetables."""

SEASON_TIPS = {
    "spring": "Check the last local frost date before planting outdoors.",
    "summer": "Water your plants regularly and provide some shade.",
    "autumn": "Cover bare soil with mulch to protect it over winter.",
    "winter": "Protect your plants from frost with covers.",
}

PLANT_TIPS = {
    "flower": "Use fertiliser to encourage blooms.",
    "vegetable": "Keep an eye out for pests!",
}


def ask_choice(prompt, choices):
    """Repeat the question until the answer matches a listed choice."""
    options = ", ".join(choices)
    while True:
        answer = input(f"{prompt} ({options}): ").strip().lower()
        if answer in choices:
            return answer
        print(f"Please choose one of the following: {options}.")


def get_advice(season, plant_type):
    """Return the two tips for a validated season and plant type."""
    return f"{SEASON_TIPS[season]}\n{PLANT_TIPS[plant_type]}"


def main():
    """Ask about the garden and print both tips."""
    season = ask_choice("Season", SEASON_TIPS)
    plant_type = ask_choice("Plant type", PLANT_TIPS)
    print(get_advice(season, plant_type))


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nGoodbye.")
