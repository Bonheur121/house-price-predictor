import joblib
import pandas as pd

# Load trained model
model = joblib.load("house_price_model.pkl")

print("🏠 Rwanda House Price Predictor (RWF)")
print("------------------------------------")

districts = [
    "Nyarugenge", "Kicukiro", "Gasabo",
    "Huye", "Musanze", "Rubavu", "Muhanga", "Nyagatare", "Gicukiro",
    "Bugesera", "Rwamagana", "Kayonza", "Ngoma", "Kirehe",
    "Burera", "Gakenke", "Rulindo", "Kamonyi", "Ruhango", "Nyanza",
    "Gisagara", "Nyaruguru", "Nyamagabe", "Rutsiro", "Karongi",
    "Nyabihu", "Ngororero", "Rusizi", "Nyamasheke", "Rubavu"
]

print("Available districts:")
print(", ".join(districts))
print("------------------------------------")

try:
    bedrooms = int(input("Enter number of bedrooms: "))
    sqm = int(input("Enter house size in square meters (sqm): "))
    location = input("Enter district: ").title()

    input_data = pd.DataFrame([[bedrooms, sqm, location]],
                              columns=["bedrooms", "sqm", "location"])

    predicted_price = model.predict(input_data)[0]
    print(f"\n💰 Predicted House Price: {predicted_price:,.0f} RWF")

except Exception as e:
    print("❌ Error:", e)
