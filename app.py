import numpy as np
import pandas as pd
from flask import Flask, jsonify, render_template, request

from predict import predict_yield  # Import prediction function

# Initialize Flask app
app = Flask(__name__)

# Crop mapping
crop_dict = {
    "Arecanut": 1,
    "Arhar/Tur": 2,
    "Bajra": 3,
    "Banana": 4,
    "Barley": 5,
    "Black pepper": 6,
    "Cardamom": 7,
    "Cashewnut": 8,
    "Castor seed": 9,
    "Coconut": 10,
    "Coriander": 11,
    "Cotton(lint)": 12,
    "Cowpea(Lobia)": 13,
    "Dry chillies": 14,
    "Garlic": 15,
    "Ginger": 16,
    "Gram": 17,
    "Groundnut": 18,
    "Guar seed": 19,
    "Horse-gram": 20,
    "Jowar": 21,
    "Jute": 22,
    "Khesari": 23,
    "Linseed": 24,
    "Maize": 25,
    "Masoor": 26,
    "Mesta": 27,
    "Moong(Green Gram)": 28,
    "Moth": 29,
    "Niger seed": 30,
    "Oilseeds total": 31,
    "Onion": 32,
    "Peas & beans (Pulses)": 33,
    "Potato": 34,
    "Ragi": 35,
    "Rapeseed & Mustard": 36,
    "Rice": 37,
    "Safflower": 38,
    "Sannhamp": 39,
    "Sesamum": 40,
    "Small millets": 41,
    "Soyabean": 42,
    "Sugarcane": 43,
    "Sunflower": 44,
    "Sweet potato": 45,
    "Tapioca": 46,
    "Tobacco": 47,
    "Turmeric": 48,
    "Urad": 49,
    "Wheat": 50,
}

# Season mapping
season_dict = {
    "Autumn": 1,
    "Kharif": 2,
    "Rabi": 3,
    "Summer": 4,
    "Whole Year": 5,
    "Winter": 6,
}

# State mapping
state_dict = {
    "Andhra Pradesh": 1,
    "Arunachal Pradesh": 2,
    "Assam": 3,
    "Bihar": 4,
    "Chhattisgarh": 5,
    "Delhi": 6,
    "Goa": 7,
    "Gujarat": 8,
    "Haryana": 9,
    "Himachal Pradesh": 10,
    "Jammu and Kashmir": 11,
    "Jharkhand": 12,
    "Karnataka": 13,
    "Kerala": 14,
    "Madhya Pradesh": 15,
    "Maharashtra": 16,
    "Manipur": 17,
    "Meghalaya": 18,
    "Mizoram": 19,
    "Nagaland": 20,
    "Odisha": 21,
    "Puducherry": 22,
    "Punjab": 23,
    "Sikkim": 24,
    "Tamil Nadu": 25,
    "Telangana": 26,
    "Tripura": 27,
    "Uttar Pradesh": 28,
    "Uttarakhand": 29,
    "West Bengal": 30,
}

column_mapping = {
    "crop": "Crop",
    "crop_year": "Crop_Year",
    "season": "Season",
    "state": "State",
    "area": "Area (in Ha)",
    "annual_rainfall": "Annual Rainfall (in mm)",
    "fertilizer": "Fertilisers (in Kg)",  # Ensure it matches model column
    "pesticide": "Pesticides (in Kg)",
}


@app.route("/")
def home():
    return render_template(
        "index.html",
        crop_options=crop_dict.keys(),
        season_options=season_dict.keys(),
        state_options=state_dict.keys(),
    )


@app.route("/predict", methods=["POST"])
def predict():
    try:
        # Get JSON data from the frontend
        data = request.get_json()
        print("Received data:", data)
        # Extract values
        input_df = {
            "Crop": crop_dict.get(data["crop"]),
            "Crop_Year": int(data["year"]),
            "Season": season_dict.get(data["season"]),
            "State": state_dict.get(data["state"]),
            "Area(in Ha)": float(data["area"]),
            "Annual_Rainfall(in mm)": float(data["annual_rainfall"]),
            "Fertilizer(in Kg)": float(data["fertilizer"]),
            "Pesticide(in Kg)": float(data["pesticide"]),
        }

        predicted_yield = predict_yield(input_df)
        print(predicted_yield)
        return jsonify({"yield": predicted_yield})

    except Exception as e:
        return jsonify({"error": str(e)}), 400


if __name__ == "__main__":
    app.run(debug=True)
