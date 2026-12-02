import os

ENTRY = (
    "One chicken breast, one deadline: bake a 1 kg pizza with 166g "
    "protein, no protein powder. Stir 210g strong flour, 90g Greek "
    "yogurt, 20g water, yeast, salt into a 320g crust (33g "
    "protein); rest 10 minutes, roll thin: blistered edges, chewy "
    "middle. Spread 120g garlic tomato sauce (2g), scatter 170g "
    "mozzarella and 30g parmesan (48g), 260g grilled chicken (81g; "
    "rotisserie works), 90g peppers, red onion and spinach (2g), "
    "drizzle 10g chilli honey. Bake on hot tray at 250C for "
    "12-14 minutes until the cheese bubbles, browns and pulls. 8 "
    "slices, ~21g protein each: smoky, garlicky, sweet heat "
    "per bite."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
