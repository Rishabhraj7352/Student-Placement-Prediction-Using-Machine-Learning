PlacementAI – Student Placement Prediction Using Machine Learning

Project Overview

PlacementAI is a machine learning-based web application designed to predict student placement opportunities based on academic performance, technical skills, communication skills, internships, projects, and other relevant factors.

The system helps students understand their placement possibilities and identify areas where they can improve their skills.

Objectives

- Predict student placement status using machine learning.
- Analyze academic and professional skills.
- Identify students' strengths and weaknesses.
- Provide personalized career improvement suggestions.
- Help students prepare for placement opportunities.

Technologies Used

- Programming Language: Python
- Machine Learning: Scikit-learn
- Algorithms: Random Forest Classifier
- Web Framework: Flask
- Frontend: HTML, CSS, JavaScript
- Dataset: Student Placement Dataset
- Tools: Jupyter Notebook, VS Code

Features

- Student placement prediction.
- Academic and skill-based analysis.
- Placement probability and confidence.
- Skill assessment.
- Personalized improvement suggestions.
- Career recommendations.
- Model performance evaluation.

Machine Learning

The project uses a Random Forest Classifier to predict whether a student is likely to be placed based on the provided input features.

The dataset is divided into:

- 80% Training Data
- 20% Testing Data

Project Structure

PlacementAI/
│
├── server.py
├── app.py
├── index.html
├── prediction.html
├── script.js
├── style.css
├── placement_model.pkl
├── placement_columns.pkl
├── Student_placement_train.csv
└── README.md

Installation and Setup

1. Clone the repository:

git clone YOUR_GITHUB_REPOSITORY_URL

2. Navigate to the project folder:

cd PlacementAI

3. Install required libraries:

pip install flask pandas numpy scikit-learn joblib

4. Run the application:

python server.py

5. Open your browser and visit:

http://127.0.0.1:5000/

Model Evaluation

The model performance can be evaluated using:

- Accuracy
- Precision
- Recall
- F1-Score
- Confusion Matrix

Future Scope

- Integration of more machine learning algorithms.
- Improved prediction accuracy.
- Advanced career recommendation system.
- Enhanced student performance analytics.
- Deployment on a cloud platform.

Author

Rishabh Raj

BCA – Gopal Narayan Singh University
Department of FITE

Conclusion

PlacementAI aims to support students by using machine learning to analyze their profiles and predict placement possibilities, helping them make better career preparation decisions.
