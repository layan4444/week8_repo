import pandas as pd
from sklearn.ensemble import IsolationForest
import pickle

 

df = pd.read_csv("features.csv")

 

model = IsolationForest(contamination=0.05)

model.fit(df)

 

with open("model.pkl", "wb") as f:

    pickle.dump(model, f)

 

print("Model trained and saved!")