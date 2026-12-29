FROM python:3.12-slim-bookworm
ENV PLAYWRIGHT_BROWSERS_PATH=/ms-playwright PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 HOME=/tmp
RUN apt-get update && apt-get install -y --no-install-recommends libatomic1 && pip install --no-cache-dir playwright==1.66.1 && playwright install --with-deps firefox && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY browser/web.py ./
USER 65532:65532
ENTRYPOINT ["python","web.py"]
