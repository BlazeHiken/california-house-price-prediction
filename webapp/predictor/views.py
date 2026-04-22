from django.shortcuts import render
import joblib
import numpy as np

# Load model + feature names
model = joblib.load("../models/house_price_model.joblib")
features = joblib.load("../models/feature_names.joblib")

def home(request):
    if request.method == "POST":
        try:
            # Get raw income separately
            raw_income = float(request.POST["median_income"])

            # Create data dictionary
            data = {
                "median_income": raw_income / 10000,   # convert here
                "housing_median_age": float(request.POST["housing_median_age"]),
                "total_rooms": float(request.POST["total_rooms"]),
                "total_bedrooms": float(request.POST["total_bedrooms"]),
                "population": float(request.POST["population"]),
                "households": float(request.POST["households"]),
                "latitude": float(request.POST["latitude"]),
                "longitude": float(request.POST["longitude"]),
            }

            # Feature engineering
            data["rooms_per_household"] = data["total_rooms"] / data["households"]
            data["bedrooms_per_room"] = data["total_bedrooms"] / data["total_rooms"]
            data["population_per_household"] = data["population"] / data["households"]

            # Ocean proximity
            ocean = request.POST["ocean_proximity"]

            for col in features:
                if "ocean_proximity_" in col:
                    data[col] = 1 if col == f"ocean_proximity_{ocean}" else 0

            # Arrange features in correct order
            final_input = [data.get(col, 0) for col in features]

            prediction = model.predict([final_input])[0]

            return render(request, "index.html", {"prediction": round(prediction, 2)})

        except Exception as e:
            return render(request, "index.html", {"error": str(e)})

    return render(request, "index.html")