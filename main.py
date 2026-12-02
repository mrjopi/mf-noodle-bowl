import os

ENTRY = """BROWN-BUTTER MISO RAMEN, ONE PACK. Broth: 15 g butter, 1 tbsp miso, 1 tbsp peanut butter, 1 tsp kimchi brine, 1 tsp sesame oil, 1/2 lime. Protein: 1 egg, 60 g rotisserie chicken. Veg: 40 g cabbage, 2 spring onions. Toppings: 1 tsp chilli crisp, 1 tsp sesame.
1. Egg in 500 ml rolling boil 6 min 30 s, then ice water 2 min; yolk jiggles like custard. 2. Same water, noodles 2 min 30 s, pull 30 s early; drain, keep 120 ml water. 3. Butter on medium 90 s till brown; off heat whisk in miso, peanut butter, brine, sesame oil, 120 ml noodle water till glossy. 4. Toss noodles 30 s, cabbage last 10 s. Bowl, top with chicken, egg, spring onion, chilli crisp, sesame, lime.
Variations: (1) Spicy-sour: miso out, 1 tbsp gochujang in, double lime. (2) Breakfast: chicken out, 2 rashers bacon crisped 3 min, fried egg.
Tips: (1) Undercook noodles: boiled to packet time they go soggy in 60 s. (2) Never boil miso: whisk off heat or it turns grainy. (3) Salt last: sachet + miso salt it already."""

def check_entry(entry: str) -> None:
    if not entry or not entry.strip():
        raise SystemExit("entry gate: ENTRY is empty")
    if not isinstance(entry, str):
        raise SystemExit("entry gate: ENTRY is not a string")
    if not (1 <= len(entry) <= 1000):
        raise SystemExit(f"entry gate: ENTRY is {len(entry)} chars, must be 1-1000")
    try:
        entry.encode("utf-8")
    except UnicodeEncodeError:
        raise SystemExit("entry gate: ENTRY is not valid UTF-8")


check_entry(ENTRY)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

with open("/output/entry.txt", encoding="utf-8") as f:
    written = f.read()
if written != ENTRY:
    raise SystemExit("entry gate: entry.txt does not match ENTRY after write")
print(f"ok: entry.txt written and verified ({len(ENTRY)} chars)")
