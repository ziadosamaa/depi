# CPU-only reproducible environment
# Build: docker build -t faceprotect .
# Run:   docker run --rm -it -v "%cd%":/app faceprotect python main.py

FROM python:3.10-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# System deps for opencv / scientific stack
RUN apt-get update && apt-get install -y --no-install-recommends \
    git \
    ffmpeg \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt /app/requirements.txt

# Upgrade pip tooling
RUN python -m pip install --upgrade pip setuptools wheel

# Install python deps
RUN python -m pip install --no-cache-dir -r /app/requirements.txt

# Copy project
COPY . /app

# Default command
CMD ["python", "main.py"]

