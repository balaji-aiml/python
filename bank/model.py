import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import pickle

df = pd.read_csv('data_banknote_authentication.csv')

x=df.iloc[:, :-1]
y=df.iloc[:, -1]

X_train, X_test, y_train, y_test = train_test_split(x, y, test_size=0.3, random_state=0)
classifier = RandomForestClassifier(n_estimators=100, random_state=0)
classifier.fit(X_train, y_train)
y_pred = classifier.predict(X_test)

#print("Predictions:", y_pred)
#print("Actual:", y_test.values)
pickle_out=open("classifier.pkl", "wb")
pickle.dump(classifier, pickle_out)
pickle_out.close()
