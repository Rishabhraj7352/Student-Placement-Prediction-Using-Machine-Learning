from flask import Flask, request, jsonify
import joblib
import pandas as pd
from pathlib import Path
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix

app = Flask(__name__, static_folder=".", static_url_path="")

BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "placement_model.pkl"
COLUMNS_PATH = BASE_DIR / "placement_columns.pkl"
DATASET_PATH = BASE_DIR / "Student_placement_train.csv"
print("CSV FILE PATH:", DATASET_PATH)
print("CSV EXISTS:", DATASET_PATH.exists())


model = joblib.load(MODEL_PATH)
columns = joblib.load(COLUMNS_PATH)
dataset = pd.read_csv(DATASET_PATH)
print("Dataset Shape:", dataset.shape)
print("Dataset Columns:", dataset.columns.tolist())
print("Placed Counts:")
print(dataset["placed"].value_counts())
@app.route("/features",methods=["GET"])
def get_features():
    return jsonify({
        "features": columns 
    })


@app.route("/")
def home():
    return app.send_static_file("login.html")
@app.route("/index")
def index_page():
    return app.send_static_file("index.html")
@app.route("/predict-page")
def predict_page():
    return app.send_static_file("prediction.html")

@app.route("/performance", methods=["GET"])
def performance():

    try:
        dataset = pd.read_csv(DATASET_PATH)

        X = dataset.reindex(columns=columns, fill_value=0)
        y = dataset["placed"]

        predictions = model.predict(X)

        accuracy = accuracy_score(y, predictions)
        precision = precision_score(y, predictions, zero_division=0)
        recall = recall_score(y, predictions, zero_division=0)
        f1 = f1_score(y, predictions, zero_division=0)

        cm = confusion_matrix(y, predictions, labels=[0, 1])

        return jsonify({
            "accuracy": round(accuracy * 100, 2),
            "precision": round(precision * 100, 2),
            "recall": round(recall * 100, 2),
            "f1_score": round(f1 * 100, 2),
            "confusion_matrix": cm.tolist(),
            "total_students": len(dataset)
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 400
@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()

        if not data or "student_data" not in data:
            return jsonify({"error": "Student data is missing"}), 400

        student_data = data["student_data"]

      
        student = pd.DataFrame([student_data], columns=columns)

        print("Received student data:", student_data)
        print("Expected columns:", columns)
        print("Input data:", student)


        student = student.apply(pd.to_numeric, errors="raise")

        prediction = int(model.predict(student)[0])
        probability = model.predict_proba(student)[0]
        confidence = round(float(max(probability)) * 100, 2)

        if prediction == 1:
            result = "Likely to Get Placed"
        else:
            result = "Likely Not to Get Placed"

        return jsonify({
    "prediction": prediction,
    "result": result,
    "confidence": confidence
})

    except Exception as e:
        return jsonify({"error": str(e)}), 400

print("SERVER FILE:", __file__)
print("AVAILABLE ROUTES:", app.url_map)
if __name__ == "__main__":
    app.run(debug=True, port=5000)