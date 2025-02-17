FROM pytorch/pytorch:2.4.1-cuda11.8-cudnn9-runtime

WORKDIR /app

RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    poppler-utils \
    tesseract-ocr \
    libgl1-mesa-glx \
    libglib2.0-0 && \
    rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app/ app/
COPY celery_app.py .

RUN mkdir -p /usr/share/nltk_data && \
    python -m nltk.downloader -d /usr/share/nltk_data stopwords && \
    python -m nltk.downloader -d /usr/share/nltk_data tokenizers && \
    python -m spacy download en_core_web_sm && \
    python -c "import os; from sentence_transformers import SentenceTransformer; SentenceTransformer(os.environ.get('EMBEDDING_MODEL', 'avsolatorio/GIST-large-Embedding-v0')); SentenceTransformer('all-MiniLM-L6-v2');" && \
    python -c "from transformers import AutoModelForSequenceClassification; \
               model = AutoModelForSequenceClassification.from_pretrained('bert-base-uncased')" && \
    python -c "from transformers import TableTransformerForObjectDetection, AutoModelForObjectDetection; \
               AutoModelForObjectDetection.from_pretrained('microsoft/table-transformer-detection', revision='no_timm'); \
               TableTransformerForObjectDetection.from_pretrained('microsoft/table-structure-recognition-v1.1-all')"


VOLUME ["/data/pdfs", "/usr/share/nltk_data"]

CMD ["celery", "-A", "celery_app", "worker", "--loglevel=info", "--concurrency=1", "--pool=solo"]