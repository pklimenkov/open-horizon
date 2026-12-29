FROM ubuntu:24.04
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
    nodejs python3 python3-cryptography ca-certificates && rm -rf /var/lib/apt/lists/*
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY gate.py room.py visit.py session.py worker.py test_room.py shore.mjs beach.mjs cards.jsonl ./
USER 65532:65532
RUN python3 -m unittest -q
CMD ["python3","room.py","serve"]
