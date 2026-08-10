From python:3.12-slim

WORKDIR /app

COPY requirments.txt

RUN pip install --no-cach-dir -r requirments.txt

COPY app/

EXPOSE 8000