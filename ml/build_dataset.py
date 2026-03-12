import pandas as pd

rain=pd.read_csv("rain.csv")

soil=pd.read_csv("soil.csv")

ndvi=pd.read_csv("ndvi.csv")

dataset=rain.merge(soil,on="time")
dataset=dataset.merge(ndvi,on="time")

dataset["rain_24h"]=dataset.rain.rolling(24).sum()

dataset.to_csv("dataset.csv")