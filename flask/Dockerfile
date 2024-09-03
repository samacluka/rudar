# Use the NVIDIA CUDA base image with Python 3.11
FROM nvidia/cuda:12.0.1-cudnn8-runtime-ubuntu20.04

# Install Python and other dependencies
RUN apt-get update && apt-get install -y \
    python3.11 \
    python3-pip \
    python3.11-dev \
    && apt-get clean && rm -rf /var/lib/apt/lists/*

# Set the working directory
WORKDIR /app

# Copy the requirements file and install dependencies
COPY requirements.txt .

RUN pip3 install --upgrade pip
RUN pip3 install --no-cache-dir -r requirements.txt

# Copy the application code into the container
COPY app/ app/
COPY app.py .

# Install NLTK data
RUN mkdir -p /usr/share/nltk_data && python3 -m nltk.downloader -d /usr/share/nltk_data stopwords

# Download the SentenceTransformer model
RUN python3 -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('avsolatorio/GIST-large-Embedding-v0')"

# Set up volumes
VOLUME ["/data/pdfs", "/usr/share/nltk_data"]

# Define the command to run the application
CMD ["python3", "app.py"]
