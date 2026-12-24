FROM python:3.12-slim

WORKDIR /app
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    BOOKMARKS_DB_PATH=/data/bookmarks-demo.db

COPY requirements.txt ./
RUN python -m pip install --no-cache-dir -r requirements.txt \
    && useradd --create-home --uid 10001 appuser \
    && install -d -o appuser -g appuser /data

COPY integration/ ./integration/
COPY modules/ ./modules/

RUN chown -R appuser:appuser /app/modules/material-catalog

USER appuser
CMD ["python", "-B", "integration/app.py"]
