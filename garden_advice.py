"""Give gardening advice for a chosen season and plant type."""


def ask_choice(prompt, choices):
    """Repeat the question until the answer matches a listed choice."""
    options = ", ".join(choices)
    while True:
        answer = input(f"{prompt} ({options}): ").strip().lower()
        if answer in choices:
            return answer
        print(f"Please choose one of the following: {options}.")


def main():
    """Ask about the garden and print both tips."""
    season = ask_choice("Season", ("summer", "winter"))
    plant_type = ask_choice("Plant type", ("flower", "vegetable"))

    if season == "summer":
        print("Water your plants regularly and provide some shade.")
    else:
        print("Protect your plants from frost with covers.")

    if plant_type == "flower":
        print("Use fertiliser to encourage blooms.")
    else:
        print("Keep an eye out for pests!")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nGoodbye.")
