from flask import Flask, request, jsonify, render_template
import pickle

app = Flask(__name__)

# Load model and vectorizer
model = pickle.load(open("../models/sentiment_model.pkl", "rb"))
vectorizer = pickle.load(open("../models/vectorizer.pkl", "rb"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    if not data or "review" not in data:
        return jsonify({"error": "No review provided"}), 400

    review = data["review"]
    review_vec = vectorizer.transform([review])

    # Use probability instead of direct class
    prob = model.predict_proba(review_vec)[0][1]   # probability of positive
    result = "Positive Review" if prob >= 0.6 else "Negative Review"  # threshold set to 0.6

    return jsonify({"prediction": result, "probability": float(prob)})

if __name__ == "__main__":
    app.run(debug=True, port=5000)
