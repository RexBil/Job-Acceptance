from src.utils import load_data
from src.preprocessing import clean_data, encode_scale_data
from src.feature_engineering import create_features
from src.model import train_model, save_model

df = load_data("data/HR_Job_Placement_Dataset.csv")

df = clean_data(df)
df = create_features(df)

target_column = "Status"  # change if different

X, y, scaler = encode_scale_data(df, target_column)

model = train_model(X, y)

save_model(model, "models/job_acceptance_model.pkl")

print("Model saved successfully!")
