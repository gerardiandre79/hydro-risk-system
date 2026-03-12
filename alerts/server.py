from flask import Flask,request
from whatsapp import send_alert

app=Flask(__name__)

@app.route("/send",methods=["POST"])

def send():

    data=request.json

    send_alert(data["risk"])

    return {"status":"sent"}

app.run(host="0.0.0.0",port=6000)