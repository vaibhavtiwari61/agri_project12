## Importing necessary libraries for the web app
import streamlit as st
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import pickle
from PIL import Image
import os
import warnings
warnings.filterwarnings('ignore')

# Set full-page background color
st.markdown(
    """
    <style>
    /* Background color for the whole page */
    .stApp {
        background-color: #f2e6e6;  /* Light pinkish background */
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Load and display banner image
img = Image.open(r"crop_prediction/crop6.png")
st.image(img, width=1700)

# Load dataset
df = pd.read_csv(r"C:\Users\VAIBHAV TIWARI\Downloads\Crop_recommendation.csv")
X = df[['N', 'P','K','temperature', 'humidity', 'ph', 'rainfall']]
y = df['label']

# Train RandomForest model
Xtrain, Xtest, Ytrain, Ytest = train_test_split(X, y, test_size=0.3, random_state=42)
RF = RandomForestClassifier(n_estimators=20, random_state=5)
RF.fit(Xtrain,Ytrain)

# Save and load the model
with open('RF.pkl', 'wb') as f:
    pickle.dump(RF, f)

RF_Model_pkl = pickle.load(open('RF.pkl','rb'))

# Prediction function
def predict_crop(nitrogen, phosphorus, potassium, temperature, humidity, ph, rainfall):
    prediction = RF_Model_pkl.predict(np.array([nitrogen, phosphorus, potassium, temperature, humidity, ph, rainfall]).reshape(1, -1))
    return prediction[0]

# Show crop image
def show_crop_image(crop_name):
    image_path = os.path.join('crop_images', crop_name.lower()+'.jpg')
    if os.path.exists(image_path):
        st.image(image_path, caption=f"Recommended crop: {crop_name}", width=400)
    else:
        st.warning("Image not found for the predicted crop.")

# Main app
def main():
    st.markdown("<h1 style='text-align: center; color: green;'>SMART CROP GUIDER</h1>", unsafe_allow_html=True)
    
    st.header("Enter Environmental Details")
    
    # Create columns for inputs
    col1, col2, col3 = st.columns(3)
    
    with col1:
        nitrogen = st.number_input("Nitrogen", min_value=0.0, max_value=240.0, value=0.0, step=0.1)
        temperature = st.number_input("Temperature (°C)", min_value=0.0, max_value=70.0, value=0.0, step=0.1)
        ph = st.number_input("pH Level", min_value=0.0, max_value=16.0, value=0.0, step=0.1)
        
    with col2:
        phosphorus = st.number_input("Phosphorus", min_value=0.0, max_value=245.0, value=0.0, step=0.1)
        humidity = st.number_input("Humidity (%)", min_value=0.0, max_value=200.0, value=0.0, step=0.1)
        
    with col3:
        potassium = st.number_input("Potassium", min_value=0.0, max_value=205.0, value=0.0, step=0.1)
        rainfall = st.number_input("Rainfall (mm)", min_value=0.0, max_value=500.0, value=0.0, step=0.1)
    
    # Custom CSS for red button
    st.markdown(
        """
        <style>
        div.stButton > button:first-child {
            background-color: red;
            color: white;
            height: 3em;
            width: 12em;
            border-radius: 10px;
            font-size: 18px;
            font-weight: bold;
        }
        </style>
        """,
        unsafe_allow_html=True
    )
    
    # Predict button
    if st.button("Recommend"):
        inputs = np.array([nitrogen, phosphorus, potassium, temperature, humidity, ph, rainfall])
        if not inputs.any() or np.isnan(inputs).any() or (inputs == 0).all():
            st.error("Please fill in all input fields with valid values before predicting.")
        else:
            prediction = predict_crop(nitrogen, phosphorus, potassium, temperature, humidity, ph, rainfall)
            st.success(f"🌾 Recommended crop: {prediction}")
            show_crop_image(prediction)

if __name__ == '__main__':
    main()
