import os

ENTRY = (
    "Make this when one chicken breast has a deadline: a "
    "1 kg pizza with 166g protein. Stir 210g strong flour, 90g Greek "
    "yogurt, 20g water, yeast, salt into a 320g crust (33g protein); "
    "rest 10 minutes, roll thin. Crisp edges, chewy middle. Spread "
    "120g garlic tomato sauce (2g), 170g mozzarella and 30g "
    "parmesan (48g), 260g grilled chicken breast (81g; rotisserie "
    "chicken works), 90g peppers, red onion and spinach (2g), and 10g "
    "chilli honey. Bake on a preheated tray at 250C for 12-14 "
    "minutes, until the cheese bubbles and browns. 8 "
    "slices, about 21g protein each, with a long cheese pull."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
