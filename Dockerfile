FROM python:3.10-slim

# Nainštaluje ffmpeg na orezávanie videí
RUN apt-get update && apt-get install -y ffmpeg curl && rm -rf /var/lib/apt-get/lists/*

WORKDIR /code

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 10000

CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "10000"]
