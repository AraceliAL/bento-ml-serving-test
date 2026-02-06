import joblib
import bentoml
import os


# Carrega el model
model = joblib.load("/Users/araceli.aznar.luque/Documents/respositories/bento-ml-serving-test/model/model.joblib")

# Registra el model amb BentoML (nom i signatures opcional)
bentoml.sklearn.save_model(
    "serving_model",
    model,
    signatures={"predict": {"batchable": True}}
)
print("Model registrat correctament!")
