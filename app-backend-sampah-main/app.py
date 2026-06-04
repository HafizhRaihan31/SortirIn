import json
import numpy as np
from PIL import Image
from fastapi import FastAPI, UploadFile, File
import tensorflow as tf

app = FastAPI(title="API Klasifikasi Sampah")

# Load Model dan Label
model = tf.keras.models.load_model('model_klasifikasi_sampah.h5')
with open('model_labels.json', 'r') as f:
    labels = json.load(f)

def preprocess_image(image: Image.Image):
    image = image.resize((224, 224))
    img_array = np.array(image) / 255.0
    if len(img_array.shape) == 2:
        img_array = np.stack([img_array] * 3, axis=-1)
    img_array = np.expand_dims(img_array, axis=0)
    return img_array

@app.get("/")
def home():
    return {"status": "API Aktif", "info": "Gunakan endpoint /predict"}

@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    image_data = Image.open(file.file)
    input_data = preprocess_image(image_data)

    prediction = model.predict(input_data)
    result_idx = str(np.argmax(prediction))
    confidence = float(np.max(prediction) * 100)

    nama_kategori = labels.get(result_idx, "Tidak Diketahui")

    return {
        "kategori": nama_kategori,
        "confidence": f"{confidence:.2f}%"
    }