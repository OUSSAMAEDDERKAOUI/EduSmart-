FROM python:3.11-slim

# Définir des variables d'environnement
# PYTHONDONTWRITEBYTECODE: Empêche Python de créer des fichiers .pyc
# PYTHONUNBUFFERED: Assure que les logs sont envoyés directement à la sortie (pratique pour Docker)
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

WORKDIR /app

RUN apt-get update \
    && apt-get install -y --no-install-recommends gcc libpq-dev \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt
RUN pip install --upgrade pip
RUN pip install --no-cache-dir bcrypt passlib[bcrypt]

COPY . .

EXPOSE 8000


CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
