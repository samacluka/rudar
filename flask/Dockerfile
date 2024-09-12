FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app/ app/
COPY celery.py .
COPY tasks.py .

RUN mkdir -p /usr/share/nltk_data && python -m nltk.downloader -d /usr/share/nltk_data stopwords
RUN python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('avsolatorio/GIST-large-Embedding-v0')"

VOLUME ["/data/pdfs", "/usr/share/nltk_data"]

# celery -A celery_app worker --loglevel=info
CMD ["celery", "-A", "celery_app", "worker", "--loglevel=info"]