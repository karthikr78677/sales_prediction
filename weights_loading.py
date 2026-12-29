import joblib
from preprocessing import data_cleaning, data_preparation_inference

obj = joblib.load("rossmann_full_pipeline.joblib")
obj["data_cleaner_func"] = data_cleaning
obj["data_prep_func"] = data_preparation_inference

joblib.dump(obj, "rossmann_full_pipeline.joblib", compress=3)
print("Saved successfully! Keys:", obj.keys())
