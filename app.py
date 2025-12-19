# ===============================
# Crop Yield Model Deployment
# ===============================

# ---- Import Libraries ----
import numpy as np
import joblib


# ---- Load Trained Model ----
model = joblib.load('25RP19523.pkl')
print("Model loaded successfully!")


# ---- Prediction Function ----
def predict_crop_yield(temperature):
    """
    Predict crop yield based on temperature input
    """
    temperature = np.array([[temperature]])  # reshape for model
    prediction = model.predict(temperature)
    return prediction[0]


# ---- User Input (Spyder Console) ----
try:
    temp_input = float(input("Enter temperature value: "))
    predicted_yield = predict_crop_yield(temp_input)

    print(f"\nPredicted Crop Yield for {temp_input}°C is: {predicted_yield:.2f}")

except ValueError:
    print("Please enter a valid numeric temperature value.")
