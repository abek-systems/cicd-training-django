FROM python:3.15-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && useradd --create-home training
COPY --chown=training:training manage.py ./
COPY --chown=training:training training ./training
COPY --chown=training:training lab ./lab
ARG BUILD_COMMIT=local-uncommitted
ARG BUILD_ID=local
ENV BUILD_COMMIT=$BUILD_COMMIT BUILD_ID=$BUILD_ID
USER training
EXPOSE 8000
CMD ["gunicorn", "training.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "2", "--access-logfile", "-"]
