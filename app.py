from flask import Flask, request, render_template, jsonify
import joblib
import pandas as pd

app = Flask(__name__)

# Load trained model
model = joblib.load("house_price_model.pkl")

# Route for home page (renders your HTML)
@app.route("/")
def home():
    return render_template("index.html")  # your front-end HTML in templates/

# API route to get prediction
@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.form  # from HTML form
        bedrooms = int(data.get("bedrooms"))
        sqm = int(data.get("sqm"))
        district = data.get("district").title()

        input_df = pd.DataFrame([[bedrooms, sqm, district]],
                                columns=["bedrooms", "sqm", "location"])
        predicted_price = model.predict(input_df)[0]

        return jsonify({
            "success": True,
            "predicted_price": f"{predicted_price:,.0f} RWF"
        })

    except Exception as e:
        return jsonify({"success": False, "error": str(e)})

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0")
