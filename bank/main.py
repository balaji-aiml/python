import uvicorn
from fastapi import FastAPI
from banknote import Banknote
import pickle
import numpy as np
import pandas as pd

app = FastAPI()
pickle_in = open("classifier.pkl", "rb")
classifier = pickle.load(pickle_in)

@app.post('/predict')
def predict_banknote(data: Banknote):
    data = data.dict()
    variance = data['variance']
    skewness = data['skewness']
    curtosis = data['curtosis']
    entropy = data['entropy']
    
    prediction = classifier.predict([[variance, skewness, curtosis, entropy]])
    
    if prediction[0] == 0:
        return {'prediction': 'The banknote is authentic'}
    else:
        return {'prediction': 'The banknote is not authentic'}
    
if __name__ == '__main__':
    uvicorn.run(app, host='127.0.01', port=8000)
