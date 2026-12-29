import joblib
import numpy as np
import pandas as pd
from fastapi import FastAPI
from  sales_input import StoreInput

# Import custom functions so joblib can resolve them on load
from preprocessing import data_cleaning, data_preparation_inference

# 1. Load the bundle ONCE when the server starts
bundle = joblib.load("rossmann_full_pipeline.joblib")
clean_func = bundle["data_cleaner_func"]
prep_func = bundle["data_prep_func"]
scaler = bundle["scaler"]
encoder = bundle["encoder"]
model = bundle["model"]
feature_columns = bundle["feature_columns"]

app = FastAPI(title="Rossmann Store Sales Prediction API")





# 3. Prediction endpoint (supports 1 store or a list of multiple stores)
@app.post("/predict")
def predict_sales(stores: list[StoreInput]):
    # Convert JSON list into a pandas DataFrame (None becomes NaN automatically)
    raw_df = pd.DataFrame([item.model_dump() for item in stores])

    # Run your exact cleaning & preprocessing pipeline
    cleaned_df = clean_func(raw_df)
    X = prep_func(cleaned_df, scaler, encoder, feature_columns)

    # Predict log sales and reverse log1p with expm1
    preds_log = model.predict(X)
    preds = np.expm1(preds_log)

    # Enforce closed-store rule
    if "Open" in cleaned_df.columns:
        preds = np.where(cleaned_df["Open"] == 0, 0.0, preds)

    # Format clean JSON output
    results = []
    for idx, pred in enumerate(preds):
        results.append({
            "Store": int(raw_df.loc[idx, "Store"]),
            "Date": str(raw_df.loc[idx, "Date"]),
            "Predicted_Sales": round(float(pred), 2)
        })

    return {"predictions": results}
