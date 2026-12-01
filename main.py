import os

ENTRY = (
    "Make this when one chicken breast in the fridge has a deadline: a "
    "1 kg pizza with 166g protein. The 320g crust (210g strong flour, "
    "90g Greek yogurt, 20g water, yeast, salt; 33g protein) blisters at "
    "the edges and stays chewy. Add 120g garlic tomato sauce (2g), 170g "
    "mozzarella plus 30g parmesan (48g), 260g grilled chicken breast "
    "(81g; rotisserie chicken works), 90g peppers, red onion and "
    "spinach (2g), then 10g chilli honey. Bake on a preheated tray at "
    "250C for 12-14 minutes, until the cheese bubbles. Eight slices, "
    "about 21g protein each, with a real cheese pull."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
