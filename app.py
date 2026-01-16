from flask import Flask,request,render_template
import pickle
import numpy as np

app = Flask(__name__)



#loading the training model
model = pickle.load(open("model/model.pkl","rb"))


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
@app.route("/predict", methods=["POST"])
def predict():
    feature = float(request.form["feature"])

    data = [[feature]]   #  2D format

    prediction = model.predict(data)[0]

    return render_template("index.html", prediction_text=f"Prediction: {prediction}")


if __name__ == "__main__":
    app.run(debug=True)