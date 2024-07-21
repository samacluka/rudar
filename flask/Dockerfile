FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY *.py .

VOLUME ["/data/pdfs"]

EXPOSE 5000

CMD ["python", "controller.py"]

