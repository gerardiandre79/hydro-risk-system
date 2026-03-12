FROM python:3.10-slim

WORKDIR /ml

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY predict.py .
COPY model.pkl .

CMD ["python","predict.py"]