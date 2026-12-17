FROM python:3.13-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Кодыг хуулна. .env-ийг хуулахгүй: нууц үг image дотор орохгүй, docker run --env-file .env-ээр өгнө
COPY app.py db.py ./
COPY static ./static

EXPOSE 5000

CMD ["python", "app.py"]
