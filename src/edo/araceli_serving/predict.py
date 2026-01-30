import requests

payload = {
    "data": {
        "feature1": 5.1,
        "feature2": 3.5,
        "feature3": 1.4,
        "feature4": 0.2
    }
}

predictions = requests.post(
    url="http://localhost:3000/predict", json=payload
)
print(predictions)
print(predictions.text)

