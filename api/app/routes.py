from fastapi import APIRouter
import requests

router=APIRouter()

@router.get("/health")

def health():

    return {"status":"ok"}

@router.get("/risk")

def risk():

    r=requests.get("http://ml:5000/predict")

    return r.json()