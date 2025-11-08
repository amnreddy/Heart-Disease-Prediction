**Heart Disease Prediction System**

This project is a Heart Disease Prediction System that uses Machine Learning (Stacking Ensemble Model) and provides a web-based interface with user authentication (Login & Registration).

The system predicts the likelihood of heart disease based on user-entered medical attributes.
It is designed for academic submission, demonstrations, and research purposes.

**How it Works:** [Click Here](https://drive.google.com/file/d/1tRDf_PYkyIQ4EaYNcNdQTsUfO7GpOQBo/view)


**The project Structure:**

heart_disease_full_project/

│

├── backend/

│   ├── app.py                  # Flask API server

│   ├── data/

│   │   └── heart_disease.csv   # Dataset used for model reference

│   └── models/

│       └── stacking_model.pkl  # Trained Ensemble ML model

│

├── frontend/

│   ├── index.html              # Homepage

│   ├── login_form.php          # User login

│   ├── register_form.php       # User registration

│   ├── main.html               # Prediction input page

│   ├── result.html             # Displays prediction output

│   ├── script.js               # Sends prediction request to backend

│   ├── config.php              # Database configuration

│   └── css/

│       └── style.css

│

├── notebooks/

│   └── 91accu_heart.ipynb       # Model training notebook

│

├── requirements.txt            # Python dependencies

└── README.md                   # Documentation


**Machine Learning Model Used**

This project uses a Stacking Ensemble Classifier, combining:

Logistic Regression

Decision Tree

XGBoost (or Random Forest based on environment)

Meta Learner (Final classifier)

Model Accuracy: ~90% (varies depending on test data)


**Database Setup**

Open MySQL / phpMyAdmin and run: CREATE DATABASE heart_db;

Create users table:  CREATE TABLE users (
  id INT AUTO_INCREMENT PRIMARY KEY,
  username VARCHAR(100),
  email VARCHAR(100),
  password VARCHAR(255)
);

Running the Project

1) Start Backend (Flask Model API)

   cd backend
   pip install -r ../requirements.txt
   python app.py

  Runs at: http://127.0.0.1:5000/

2) Start Frontend (Login System + UI)
  cd frontend
  php -S localhost:8080

  Open in browser: http://localhost:8080


