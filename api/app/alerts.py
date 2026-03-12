import requests

if risk>0.7:

    requests.post(
        "http://alerts:6000/send",
        json={"risk":risk}
    )