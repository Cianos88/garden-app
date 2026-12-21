# Garden Advice

Choose a season and a plant type to get two gardening tips in the terminal. The first tip covers the time of year and the second covers the plant.

## Run locally

Install Git and Python 3.8 or later. The program uses only the Python standard library.

```sh
git clone https://github.com/Cianos88/garden-app.git
cd garden-app
python3 garden_advice.py
```

On Windows, use `py` in place of `python3`.

## Example

```text
Season (spring, summer, autumn, winter): spring
Plant type (flower, vegetable): vegetable
Check the last local frost date before planting outdoors.
Keep an eye out for pests!
```

If you mistype a choice, the program repeats that question. Capital letters and spaces around the answer are fine.

## Tests

```sh
python3 -m unittest -v
```

The tests cover all eight combinations, the original summer example and how the prompts handle blank or unsupported answers.

## Design

The original script always returned summer advice for flowers. I added [interactive prompts](https://github.com/Cianos88/garden-app/pull/3) and then separated the advice from the input. The prompts use the dictionary keys, so adding a plant to `PLANT_TIPS` also adds it to the menu.
