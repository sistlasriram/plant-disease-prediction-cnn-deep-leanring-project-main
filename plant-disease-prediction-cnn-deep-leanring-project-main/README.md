# plant-disease-prediction-cnn-deep-leanring-project

This repository contains a CNN image classifier for plant disease prediction.

## Run the app

Use Python 3.10–3.13, then install dependencies and start Streamlit:

```powershell
python -m pip install -r app/requirements.txt
python -m streamlit run app/main.py
```

## Deploy to Render

Connect this repository to Render and deploy it as a Blueprint using
`render.yaml`. The service uses a 2 GB instance for TensorFlow model loading;
check [Render compute pricing](https://render.com/pricing) before confirming
deployment.

The original Google Drive model link is unavailable. The compatible trained
model is available from [Hugging Face](https://huggingface.co/mridulverma/plant_disease_prediction_model).
It is included at `app/trained_model/plant_disease_prediction_model.h5`. The
model expects 128 × 128 RGB images and predicts the 38 classes in
`app/class_indices.json`.

Dataset: [PlantVillage on Kaggle](https://www.kaggle.com/datasets/abdallahalidev/plantvillage-dataset).

