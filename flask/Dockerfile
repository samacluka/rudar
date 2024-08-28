FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app/ app/
COPY app.py .

VOLUME ["/data/pdfs"]

EXPOSE 5000

CMD ["python", "app.py"]

