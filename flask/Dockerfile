# Base stage
FROM pytorch/pytorch:2.4.1-cuda11.8-cudnn9-runtime

# Set work directory
WORKDIR /app

# Install system dependencies including tesseract and OpenGL libraries
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    poppler-utils \
    tesseract-ocr \
    libgl1-mesa-glx \
    libglib2.0-0 && \
    rm -rf /var/lib/apt/lists/*

# Copy only requirements to leverage Docker layer caching
COPY requirements.txt .

# Install dependencies with no cache for a cleaner image
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application files
COPY app/ app/
COPY celery_app.py .

# Pre-load NLTK data and SentenceTransformer model to avoid downloading every time
RUN mkdir -p /usr/share/nltk_data && \
    python -m nltk.downloader -d /usr/share/nltk_data stopwords && \
    python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('avsolatorio/GIST-large-Embedding-v0')" && \
    python -c "from transformers import TableTransformerForObjectDetection, AutoModelForObjectDetection; AutoModelForObjectDetection.from_pretrained('microsoft/table-transformer-detection', revision='no_timm'); TableTransformerForObjectDetection.from_pretrained('microsoft/table-structure-recognition-v1.1-all')"

# Data directories as volumes (if needed)
VOLUME ["/data/pdfs", "/usr/share/nltk_data"]

# Set the command for running celery
CMD ["celery", "-A", "celery_app", "worker", "--loglevel=info", "--concurrency=1", "--pool=solo"]