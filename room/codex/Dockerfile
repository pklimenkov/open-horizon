FROM node:24-bookworm-slim
RUN apt-get update && apt-get install -y --no-install-recommends ca-certificates && rm -rf /var/lib/apt/lists/*
RUN npm install -g @openai/codex@0.162.1 --ignore-scripts && codex --version
COPY visit.mjs /opt/visit.mjs
ENV HOME=/tmp CODEX_HOME=/private/home
WORKDIR /tmp
USER 65532:65532
CMD ["node","/opt/visit.mjs"]
