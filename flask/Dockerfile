# Base stage
FROM pytorch/pytorch:2.4.0-cuda11.7-cudnn8-runtime as base

# Set work directory
WORKDIR /app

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
    python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('avsolatorio/GIST-large-Embedding-v0')"

# Data directories as volumes (if needed)
VOLUME ["/data/pdfs", "/usr/share/nltk_data"]

# Final image for celery execution
FROM pytorch/pytorch:2.4.1-cuda12.4-cudnn9-runtime as final

# Set work directory again
WORKDIR /app

# Copy necessary files from the base image (reduces image size)
COPY --from=base /app /app
COPY --from=base /usr/share/nltk_data /usr/share/nltk_data

# Set the command for running celery
CMD ["celery", "-A", "celery_app", "worker", "--loglevel=info", "--concurrency=1", "--pool=solo"]