# Multi-Agent Persistent Gateway Container (Hermes + OpenClaw + Strix)
FROM node:22-bookworm-slim

# Install system runtime & Python dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    python3 \
    python3-pip \
    python3-venv \
    git \
    curl \
    ca-certificates \
    procps \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY package*.json ./
RUN npm install --omit=dev

COPY . /app

# Expose Gateway & Dashboard ports
EXPOSE 18789
EXPOSE 10000
EXPOSE 3000

ENV NODE_ENV=production

# Run health check server
CMD ["node", "server.js"]
