import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

data=pd.read_csv("dataset.csv")

X=data[[
"rain",
"rain_24h",
"soil_moisture",
"ndvi"
]]

y=data["landslide_event"]

model=RandomForestClassifier(
    n_estimators=80,
    max_depth=6
)

model.fit(X,y)

joblib.dump(model,"model.pkl")