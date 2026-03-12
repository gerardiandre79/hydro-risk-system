import pandas as pd
import numpy as np

def build_dataset():

    n=5000

    data=pd.DataFrame({

        "rain_24h":np.random.gamma(2,5,n),
        "rain_72h":np.random.gamma(3,7,n),
        "soil_moisture":np.random.rand(n),
        "slope":np.random.rand(n)*45,
        "ndvi":np.random.rand(n),
        "elevation":np.random.rand(n)*2000
    })

    data["landslide"]=(
        (data.rain_72h>30) &
        (data.slope>20) &
        (data.soil_moisture>0.6)
    ).astype(int)

    data.to_csv("dataset.csv")

if __name__=="__main__":

    build_dataset()