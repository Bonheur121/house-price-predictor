import pandas as pd
import random

# ===== All 30 Districts in Rwanda =====
districts = [
    "Nyarugenge", "Kicukiro", "Gasabo",
    "Huye", "Musanze", "Rubavu", "Muhanga", "Nyagatare", "Gicumbi",
    "Bugesera", "Rwamagana", "Kayonza", "Ngoma", "Kirehe",
    "Burera", "Gakenke", "Rulindo", "Kamonyi", "Ruhango", "Nyanza",
    "Gisagara", "Nyaruguru", "Nyamagabe", "Rutsiro", "Karongi",
    "Nyabihu", "Ngororero", "Rusizi", "Nyamasheke", "Rubavu"
]

# ===== Location price weights =====
location_weight = {
    "Nyarugenge": 3.0,
    "Kicukiro": 2.5,
    "Gasabo": 2.0
}
default_weight = 1.2

data = []
NUM_ROWS = 5000

for _ in range(NUM_ROWS):
    bedrooms = random.randint(1, 6)
    sqm = random.randint(40, 300)
    location = random.choice(districts)

    weight = location_weight.get(location, default_weight)

    # Realistic Rwanda pricing formula (RWF)
    base_price = (
        1_000_000 * bedrooms +
        250_000 * sqm +
        15_000_000 * weight
    )

    noise = random.randint(-3_000_000, 3_000_000)
    price = max(5_000_000, base_price + noise)

    data.append([bedrooms, sqm, location, int(price)])

df = pd.DataFrame(data, columns=["bedrooms", "sqm", "location", "price_rwf"])
df.to_csv("rwanda_house_prices_dataset.csv", index=False)

print("✅ Dataset created successfully (minimum price ≥ 5,000,000 RWF).")
print(df.head())
