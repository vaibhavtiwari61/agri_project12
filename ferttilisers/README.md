Crop–Fertilizer Prediction System

A machine-learning based web application built using Flask that predicts the best suitable fertilizer based on soil, crop, nutrients (NPK), and environmental conditions.

🚀 Features

Predicts the most suitable fertilizer for a given crop.

User inputs:

Temperature

Humidity

Moisture

Soil Type

Crop Type

Nitrogen (N)

Phosphorus (P)

Potassium (K)

Clean & responsive Flask frontend.

Supports image, text, and result display.

Easily deployable on any platform (Render, Railway, Localhost, etc.)

📁 Project Structure
project-folder/
│
├── app.py
├── model.pkl
├── requirements.txt
│
├── static/
│   ├── Fertilizer1.jpg
└── templates/
    └── index.html

 Input Parameters
Parameter	Description
Temperature	Air temperature in °C
Humidity	Relative humidity (%)
Moisture	Soil moisture level
Soil Type	Black, Clayey, Loamy, Red, Sandy
Crop Type	Barley, Cotton, Groundnut, Maize, Millets, etc.
Nitrogen (N)	Available nitrogen in soil
Phosphorus (P)	Available phosphorus
Potassium (K)	Available potassium
 Model Used

A supervised machine-learning model (RandomForest / DecisionTree / Custom ML model) trained on curated agricultural soil–crop–nutrient datasets.

Input → 8 (Numerical + Category encoded)

Output → Recommended Fertilizer Type
Examples:

Nitrogen

Urea

Potash

Compost

DAP

NPK

etc.

 How to Run Locally
1️⃣ Clone the project
git clone https://github.com/your-username/crop-fertilizer-prediction.git
cd crop-fertilizer-prediction

2️⃣ Create a virtual environment
python -m venv venv

3️⃣ Activate it

Windows:

venv\Scripts\activate


Linux/Mac:

source venv/bin/activate

4️⃣ Install dependencies
pip install -r requirements.txt

5️⃣ Run Flask app
python app.py


Open in browser:
👉 http://127.0.0.1:5000/

🖼️ Screenshots
<img width="1900" height="1022" alt="Screenshot 2026-01-26 231524" src="https://github.com/user-attachments/assets/4a9aa13c-79f7-4b6d-9794-485af10953e5" />
<img width="1876" height="1031" alt="Screenshot 2026-01-26 232509" src="https://github.com/user-attachments/assets/6af422b6-21f9-4ba2-9597-3d5e66b34c3d" />

/screenshots
│── prediction_page.png
│── result.png

📦 Requirements (requirements.txt)
Flask
numpy
pandas
scikit-learn

 Future Enhancements

Add rainfall and soil pH as inputs

Add crop recommendation module

Add fertilizer quantity dosage recommendation

Deploy with Docker + CI/CD

Add voice-based input for farmers

🤝 Contributing

Pull requests are welcome. For significant changes, please open an issue to discuss what you'd like to modify.

📜 License

This project is open-source under the MIT License.
