import requests
import pandas as pd

LAT=40.85
LON=14.27

def fetch_rain():

    url=f"https://power.larc.nasa.gov/api/temporal/hourly/point"

    params={
        "latitude":LAT,
        "longitude":LON,
        "parameters":"PRECTOT",
        "community":"RE"
    }

    r=requests.get(url,params=params)

    data=r.json()

    rain=data["properties"]["parameter"]["PRECTOT"]

    df=pd.DataFrame(list(rain.items()),columns=["time","rain"])

    return df