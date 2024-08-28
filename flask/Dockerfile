FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app/ app/
COPY app.py .

RUN mkdir -p /usr/share/nltk_data && python -m nltk.downloader -d /usr/share/nltk_data stopwords
RUN python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('avsolatorio/GIST-large-Embedding-v0')"

VOLUME ["/data/pdfs", "/usr/share/nltk_data"]

EXPOSE 5000

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "--timeout", "9999", "app:create_app()"]

