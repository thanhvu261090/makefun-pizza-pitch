import os

ENTRY = (
    "A whole kilo of pizza that eats like a cheat meal and fuels like a gym meal. "
    "The base is 250 g flour folded into 300 g Greek yoghurt - no yeast, no waiting, "
    "just a soft, chewy crust that bakes crisp in a home oven. Spread 100 g tomato sauce, "
    "then 120 g mozzarella, 100 g sliced chicken breast and 60 g turkey pepperoni: "
    "about 130 g of protein across the full kilo, roughly 32 g a slice. Finish with peppers "
    "and a pinch of oregano, bake 12 minutes at 220°C, and slice into four. Crispy edges, "
    "stretchy cheese, real toppings - a kilo of pizza you can actually finish and feel good about."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
