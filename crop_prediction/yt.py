## Importing necessary libraries for the web app
import streamlit as st
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle
import os
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import classification_report
from sklearn import metrics
from sklearn import tree
from sklearn.metrics import accuracy_score
import warnings
warnings.filterwarnings('ignore')
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

# Display Images
# import Image from pillow to open images
from PIL import Image
img = Image.open(r"c:\Users\Ankit kumar\Downloads\crop.png")
# display image using streamlit
# width is used to set the width of an image
st.image(img)

df = pd.read_csv(r"C:\Users\Ankit kumar\Downloads\Fertilizer .csv")

#features = df[['temperature', 'humidity', 'ph', 'rainfall']]
X=df[r"C:\Users\Ankit kumar\Downloads\Fertilizer .csv"]
y = df['Fertilizer Name']
labels = df['Fertilizer Name']

# Split the data into training and testing sets
Xtrain, Xtest, Ytrain, Ytest = train_test_split(X, y, test_size=0.3, random_state=42)
RF = RandomForestClassifier(n_estimators=20, random_state=5)
RF.fit(Xtrain,Ytrain)
predicted_values = RF.predict(Xtest)
x = metrics.accuracy_score(Ytest, predicted_values)


# Function to load and display an image of the predicted crop
def show_crop_image(crop_name):
    # Assuming we have a directory named 'crop_images' with images named as 'crop_name.jpg'
    image_path = os.path.join('crop_images', crop_name.lower()+'.jpg')
    if os.path.exists(image_path):
        st.image(image_path, caption=f"Recommended crop: {crop_name}", use_column_width=True)
    else:
        st.error("Image not found for the predicted crop.")


import pickle
# Dump the trained Naive Bayes classifier with Pickle
RF_pkl_filename = 'RF.pkl'
# Open the file to save as pkl file
RF_Model_pkl = open(RF_pkl_filename, 'wb')
pickle.dump(RF, RF_Model_pkl)
# Close the pickle instances
RF_Model_pkl.close()


#model = pickle.load(open('RF.pkl', 'rb'))
RF_Model_pkl=pickle.load(open('RF.pkl','rb'))

## Function to make predictions
def predict_crop(Temparature, Humidity , Moisture, Soil_Type, Crop_Type,Nitrogen, Potassium, Phosphorous, Fertilizer_Name):
    # # Making predictions using the model
    prediction = RF_Model_pkl.predict(np.array([Temparature, Humidity , Moisture, Soil_Type, Crop_Type,Nitrogen, Potassium, Phosphorous, Fertilizer_Name]).reshape(1, -1))
    return prediction

## Streamlit code for the web app interface
def main():  
    # # Setting the title of the web app
    st.markdown("<h1 style='text-align: center;'>SMART CROP RECOMMENDATIONS", unsafe_allow_html=True)
    
    st.sidebar.title("AgriSens")
    # # Input fields for the user to enter the environmental factors
    st.sidebar.header("Enter Crop Details")
    Nitrogen = st.sidebar.number_input("Nitrogen", min_value=0.0, max_value=140.0, value=0.0, step=0.1)
    Phosphorus = st.sidebar.number_input("Phosphorus", min_value=0.0, max_value=145.0, value=0.0, step=0.1)
    Potassium = st.sidebar.number_input("Potassium", min_value=0.0, max_value=205.0, value=0.0, step=0.1)
    Temperature = st.sidebar.number_input("Temperature (°C)", min_value=0.0, max_value=51.0, value=0.0, step=0.1)
    Humidity = st.sidebar.number_input("Humidity (%)", min_value=0.0, max_value=100.0, value=0.0, step=0.1)
    Moisture = st.sidebar.number_input("pH Level", min_value=0.0, max_value=14.0, value=0.0, step=0.1)
    Soil_Type= st.sidebar.selectbox(
    "Select Crop Type",
    options=["Sandy","Loamy","Black","Red","Clayey"])
    Crop_Type = st.sidebar.selectbox(
    "Select Crop Type",
    options=["Wheat", "Maize", "Barley", "Cotton", "Sugarcane", "Soybean","	Tobacco","Paddy","	Millets","Oil seeds","Pulses","Ground Nuts"])
    inputs=[[Nitrogen, Phosphorus, Potassium, Temperature, Humidity, Moisture,Soil_Type,Crop_Type]]                                               
   
    # # Validate inputs and make prediction
    inputs = np.array([[Nitrogen, Phosphorus, Potassium, Temperature, Humidity, Moisture,Soil_Type,Crop_Type]])
    if st.sidebar.button("Predict"):
        if not inputs.any() or np.isnan(inputs).any() or (inputs == 0).all():
            st.error("Please fill in all input fields with valid values before predicting.")
        else:
            prediction = predict_crop(Nitrogen, Phosphorus, Potassium, Temperature, Humidity, Moisture,Soil_Type,Crop_Type)
            st.success(f"The recommended crop is: {prediction[0]}")


## Running the main function
if __name__ == '__main__':
    main()
