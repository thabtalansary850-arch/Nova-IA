FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY nova ./nova
ENV PORT=8080
CMD ["sh","-c","uvicorn nova.main:app --host 0.0.0.0 --port ${PORT}"]
