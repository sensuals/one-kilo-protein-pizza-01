import os

ENTRY = (
    "Bake this tonight: a full 1 kg pizza with 166g of protein and no "
    "diet-pizza sadness. The crust (320g: 210g strong flour, 90g Greek "
    "yogurt, 20g water, yeast and salt) bakes blistered and chewy, good "
    "for 33g protein. Spread 120g garlicky tomato sauce (2g), then 170g "
    "mozzarella and 30g parmesan (48g) for a proper cheese pull. Pile on "
    "260g grilled chicken breast (81g), 90g peppers, red onion and "
    "spinach (2g), and finish with 10g chilli honey. Bake on a hot tray "
    "at 250C for 12-14 minutes. Eight slices, about 21g protein each: "
    "meal prep that eats like a Friday night."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
