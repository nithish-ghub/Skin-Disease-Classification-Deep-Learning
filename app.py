from flask import Flask, render_template, request
import tensorflow as tf
import numpy as np
from PIL import Image

app = Flask(__name__)

model = tf.keras.models.load_model("model/skin_disease_model.h5")

with open("model/class_names.txt", "r") as f:
    class_names = [line.strip() for line in f.readlines()]

disease_names = {
    "akiec": "Actinic Keratoses",
    "bcc": "Basal Cell Carcinoma",
    "bkl": "Benign Keratosis",
    "df": "Dermatofibroma",
    "mel": "Melanoma",
    "nv": "Melanocytic Nevus",
    "vasc": "Vascular Lesion"
}

@app.route("/", methods=["GET", "POST"])
def home():

    prediction = None

    if request.method == "POST":

        file = request.files["image"]

        img = Image.open(file).convert("RGB")
        img = img.resize((128, 128))

        img_array = np.array(img) / 255.0
        img_array = np.expand_dims(img_array, axis=0)

        pred = model.predict(img_array)

        prediction = disease_names[class_names[np.argmax(pred)]]

    return render_template("index.html", prediction=prediction)

if __name__ == "__main__":
    app.run(debug=True)