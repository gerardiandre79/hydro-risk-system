FROM python:3.10-slim

WORKDIR /etl

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY etl.py .

CMD ["python","etl.py"]