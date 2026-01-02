# Wir nutzen Python 3.11 Slim (klein & schnell)
FROM python:3.11-slim

# Arbeitsverzeichnis
WORKDIR /app

# 1. System-Abhängigkeiten installieren
# Wir fügen --no-install-recommends hinzu, um Platz zu sparen
# rm -rf bereinigt den apt-cache sofort
RUN apt-get update && apt-get install -y --no-install-recommends \
    libgl1-mesa-glx \
    libglib2.0-0 \
    libsm6 \
    libxext6 \
    ffmpeg \
    && rm -rf /var/lib/apt/lists/*

# 2. WICHTIG: PyTorch CPU-Version ZUERST installieren
# Das verhindert, dass 'ultralytics' später die riesige GPU-Version zieht.
# Das spart dir ca. 3-5 GB!
RUN pip install --no-cache-dir torch torchvision --index-url https://download.pytorch.org/whl/cpu

# 3. Jetzt erst requirements kopieren und installieren
COPY requirements.txt .
# Wir installieren den Rest, wobei ultralytics jetzt merkt "Aha, Torch ist schon da"
RUN pip install --no-cache-dir -r requirements.txt

# 4. Den Code kopieren
# Hinweis: Durch .dockerignore (siehe unten) verhindern wir, dass Müll mitkopiert wird
COPY . .

# Port freigeben
EXPOSE 5000

# Environment Variables
ENV PYTHONUNBUFFERED=1

# Startbefehl
CMD ["python", "app.py"]