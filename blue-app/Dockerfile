FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .
COPY templates/ templates/

EXPOSE 5000

# Set default environment variable for blue app
ENV APP_VERSION=BLUE-v1

CMD ["python", "app.py"]
