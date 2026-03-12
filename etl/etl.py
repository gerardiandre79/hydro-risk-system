import requests
import pandas as pd
import psycopg2
import time
import os

conn=psycopg2.connect(

    dbname=os.getenv("POSTGRES_DB"),
    user=os.getenv("POSTGRES_USER"),
    password=os.getenv("POSTGRES_PASSWORD"),
    host="db"
)

def fetch_weather():

    try:

        r=requests.get("https://api.open-meteo.com/v1/forecast?latitude=45&longitude=9&hourly=rain")

        data=r.json()

        rain=data["hourly"]["rain"][0]

        return rain

    except:

        return 0


def store(rain):

    cur=conn.cursor()

    cur.execute(

        "INSERT INTO risk_events (risk) VALUES (%s)",

        (rain,)
    )

    conn.commit()


while True:

    rain=fetch_weather()

    store(rain)

    print("etl cycle")

    time.sleep(600)