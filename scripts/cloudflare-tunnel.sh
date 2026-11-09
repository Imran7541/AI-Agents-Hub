#!/usr/bin/env bash
# AI Agents Hub: Cloudflare Tunnel Launcher
# Exposes local Hermes Gateway & Dashboard securely to the internet.
set -euo pipefail

PORT="${1:-9119}"
CLOUDFLARED="$HOME/.local/bin/cloudflared"

if [ ! -x "$CLOUDFLARED" ]; then
    if command -v cloudflared >/dev/null 2>&1; then
        CLOUDFLARED="$(command -v cloudflared)"
    else
        echo "❌ cloudflared binary not found in $HOME/.local/bin or PATH."
        exit 1
    fi
fi

echo "======================================================"
echo "  Cloudflare Zero-Trust Tunnel for AI Agents Hub     "
echo "  Target: http://127.0.0.1:$PORT                     "
echo "======================================================"
echo "Starting Cloudflare Quick Tunnel... (Press Ctrl+C to stop)"
echo ""

exec "$CLOUDFLARED" tunnel --url "http://127.0.0.1:$PORT" --no-autoupdate
