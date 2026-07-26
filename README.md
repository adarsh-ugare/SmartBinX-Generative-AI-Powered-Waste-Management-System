# ♻️ SmartBinX – AI-Powered E-Waste Management System

SmartBinX is an AI-powered e-waste management application that helps identify electronic waste using Computer Vision and provides detailed material composition along with recycling recommendations.

The application is built using **Python, Streamlit, TensorFlow, and CNN** to promote sustainable electronic waste disposal through intelligent classification.

---

#  Features

-  Upload an image of electronic waste
-  AI-powered e-waste classification using CNN
-  Detect different categories of electronic waste
-  Display confidence score for predictions
-  View material composition (Plastic, Copper, Aluminum, Lithium, etc.)
-  Recycling and disposal recommendations
-  Recent prediction history
-  Clean and interactive Streamlit dashboard

---

#  Tech Stack

## Frontend
- Streamlit

## Programming Language
- Python

## Machine Learning
- TensorFlow
- Keras
- Convolutional Neural Network (CNN)

## Data Processing
- NumPy
- Pandas
- Pillow (PIL)

## Database
- SQLite

---

#  Project Structure

```
SmartBinX/

│── app.py
│── model.h5
│── database.db
│── requirements.txt
│── README.md
│
├── dataset/
├── uploads/
├── models/
└── assets/
```

---

#  How It Works

1. Upload an image of electronic waste.
2. The CNN model preprocesses the image.
3. The trained model predicts the waste category.
4. Material composition is retrieved from the database.
5. Recycling information and disposal recommendations are displayed.
6. The prediction is saved for future reference.

---

# Installation

## Clone Repository

```bash
git clone https://github.com/adarsh-ugare/SmartBinX-EWaste-Management-System.git
```

## Navigate to the Project

```bash
cd SmartBinX-EWaste-Management-System
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
streamlit run app.py
```

Open your browser:

```
http://localhost:8501
```

---

#  Model Workflow

```
Image Upload
      │
      ▼
Image Preprocessing
      │
      ▼
CNN Classification Model
      │
      ▼
Predicted E-Waste Category
      │
      ▼
Material Composition Lookup
      │
      ▼
Recycling Recommendation
      │
      ▼
Prediction History
```

---

#  Features Demonstrated

- Image Upload
- Waste Classification
- Prediction Confidence
- Material Composition
- Recycling Suggestions
- Prediction History

---

#  Future Improvements

- Real-time camera detection
- Barcode & QR code support
- Mobile application
- IoT Smart Bin integration
- Cloud deployment
- Multi-language support
- Expanded e-waste categories

---

- GitHub: https://github.com/adarsh-ugare
- LinkedIn: https://www.linkedin.com/in/adarshugare

---

## ⭐ If you found this project useful, please consider giving it a Star!
