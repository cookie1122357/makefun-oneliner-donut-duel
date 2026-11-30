import os

# Entry: one complete donut recipe for 1 kg of high-protein flour, kept under 1000 characters.
LINE = (
    "1kg High-Protein Donuts \u2014 Mix 1kg high-protein flour, 12g instant yeast, 120g sugar, "
    "15g salt, 3 eggs, 500ml warm milk (40\u00b0C), 80g soft butter. Knead 12 min until smooth and "
    "elastic; rest 10 min. First proof 60 min until doubled. Roll 1.5cm thick, cut rings, proof "
    "30 min. Fry at 175\u00b0C, 90 sec per side until golden. Drain 2 min. Toppings: (1) vanilla "
    "glaze \u2014 200g icing sugar + 60ml milk + 1 tsp vanilla; (2) cinnamon sugar \u2014 150g sugar "
    "+ 2 tsp cinnamon, toss while warm. Tips: (1) keep oil at 175\u00b0C, or the outside burns while "
    "the middle stays raw; (2) don't over-proof \u2014 puffy rings collapse in the oil; (3) fry in "
    "small batches so the oil stays hot and donuts stay crisp, not greasy."
)

def main():
    text = LINE.strip()
    if not text or len(text) > 1000:
        raise ValueError("entry must be 1-1000 characters, got %d" % len(text))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
