import joblib
import logging
import bentoml
import pandas as pd
import numpy as np
from pydantic import BaseModel

logging.basicConfig(level=logging.INFO, force=True)
logger = logging.getLogger(__name__)

class VariableInput(BaseModel):
    sepal_length_m: float = 0.5
    sepal_width_cm: float = 3.5
    petal_length_cm: float = 1.5
    petal_width_cm: float = 0.2

# load scaler
model = joblib.load("/Users/araceli.aznar/ds-repos/testing/edo-ds-ml-lib-araceli-serving/model/model.joblib")
# Save it to BentoML
bentoml.sklearn.save_model("araceli_model", model)
model = bentoml.sklearn.get("araceli_model:latest")

@bentoml.service(name="araceli_serving", traffic={"timeout": 60})
class ModelService:
    def __init__(self):
        self.model_object = model.load_model()

    @bentoml.api
    def predict(self, data: VariableInput) -> np.ndarray:
        logger.info(f"Predicting with data={data}...")
        df = pd.DataFrame([data.model_dump()])
        prediction = self.model_object.predict(df)
        logger.info(f"Prediction result: {prediction}.")
        return np.array(prediction)

