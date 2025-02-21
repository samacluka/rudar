FROM pytorch/pytorch:2.6.0-cuda11.8-cudnn9-runtime

ARG EMBEDDING_MODEL
ENV HF_HUB_DOWNLOAD_TIMEOUT=600
ENV GIT_PYTHON_REFRESH=quiet
ENV CA_CERT_PATH=/etc/ssl/certs/ca-certificates.crt

WORKDIR /app

RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    ca-certificates \
    poppler-utils \
    tesseract-ocr \
    libgl1-mesa-glx \
    libglib2.0-0 && \
    rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app/ app/
COPY celery_app.py .

RUN mkdir -p /usr/share/nltk_data
RUN python -m spacy download en_core_web_sm
RUN python -c "import nltk; nltk.download('stopwords', download_dir='/usr/share/nltk_data'); nltk.download('punkt', download_dir='/usr/share/nltk_data');"
RUN python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('${EMBEDDING_MODEL}'); SentenceTransformer('all-MiniLM-L6-v2');"
RUN python -c "from transformers import AutoModelForSequenceClassification; \
               model = AutoModelForSequenceClassification.from_pretrained('bert-base-uncased')"
RUN python -c "from transformers import TableTransformerForObjectDetection, AutoModelForObjectDetection; \
               AutoModelForObjectDetection.from_pretrained('microsoft/table-transformer-detection', revision='no_timm'); \
               TableTransformerForObjectDetection.from_pretrained('microsoft/table-structure-recognition-v1.1-all')"

RUN mkdir -p /etc/ssl/certs
RUN openssl req -x509 -newkey rsa:4096 -keyout ${CA_CERT_PATH} \
    -out /etc/ssl/certs/ca-cert.pem -days 365 -nodes \
    -subj "/CN=MyCA/O=RUDAR/C=US"

VOLUME ["/data/pdfs", "/usr/share/nltk_data"]

CMD ["celery", "-A", "celery_app", "worker", "--loglevel=info", "--concurrency=1", "--pool=solo"]