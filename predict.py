import joblib
import numpy as np
import pandas as pd


# Load the saved blended model and preprocessing transformers correctly
rf= joblib.load("model.pkl")  # ✅ Fix unpacking issue

def predict_yield(input_data):
  
    try:
        input_features = pd.DataFrame([input_data])

        output = rf.predict(input_features)
        final_prediction = max(round(float(output[0]), 2), 0) 
        
        return final_prediction  

    except Exception as e:
        return f"Error: {str(e)}"
