FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    ARABICA_ENV=production \
    ARABICA_USE_HF=0 \
    ARABICA_ALLOW_UNAUTH_EVAL=0 \
    ARABICA_WORKERS=1

WORKDIR /app

COPY pyproject.toml .
COPY app ./app
RUN pip install --no-cache-dir .

COPY . .

EXPOSE 8000
CMD ["sh", "-c", "uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers ${ARABICA_WORKERS}"]
