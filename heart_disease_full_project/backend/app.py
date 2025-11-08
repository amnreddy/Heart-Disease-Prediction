from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import numpy as np
import pandas as pd

# Initialize the Flask app
app = Flask(__name__)

# Enable CORS
CORS(app)

# Load the trained stacking model
with open('stacking_model.pkl', 'rb') as f:
    model = pickle.load(f)

# Define the /predict endpoint
@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Parse incoming JSON
        data = request.json

        # Define feature names (these must match the training data)
        feature_names = ['age', 'sex', 'cp', 'trestbps', 'chol', 'fbs',
                         'restecg', 'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal']

        # Create a DataFrame for prediction
        features = pd.DataFrame([data], columns=feature_names)

        # Make a prediction
        prediction = model.predict(features)
        return jsonify({'prediction': int(prediction[0])})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

# Start the Flask app
if __name__ == '__main__':
    app.run(debug=True)