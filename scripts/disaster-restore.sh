#!/usr/bin/env bash
# AI Agents Hub: 1-Click Disaster Recovery Restore Script
# Restores Hermes, OpenClaw, and Agent environments on any fresh Linux/macOS machine.
set -euo pipefail

HUB_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$HUB_DIR"

echo "======================================================"
echo "  AI Agents Hub: Disaster Recovery & Restore Engine  "
echo "======================================================"

echo "1. Checking directory symlinks..."
mkdir -p "$HOME/.local/bin"

if [ ! -L "$HOME/.hermes" ]; then
    echo "Linking ~/.hermes -> $HUB_DIR/hermes"
    ln -sfn "$HUB_DIR/hermes" "$HOME/.hermes"
fi

if [ ! -L "$HOME/.openclaw" ]; then
    echo "Linking ~/.openclaw -> $HUB_DIR/openclaw"
    ln -sfn "$HUB_DIR/openclaw" "$HOME/.openclaw"
fi

echo "2. Ensuring executable permissions on agent dispatchers..."
chmod +x "$HUB_DIR/hermes/bin/hermes-dispatch" || true
chmod +x "$HUB_DIR/scripts/"*.sh || true

echo "3. Checking environment configuration (.env)..."
if [ ! -f "$HUB_DIR/hermes/.env" ]; then
    if [ -f "$HUB_DIR/.env.example" ]; then
        echo "Creating hermes/.env from template..."
        cp "$HUB_DIR/.env.example" "$HUB_DIR/hermes/.env"
        echo "⚠️  Please populate your API keys in $HUB_DIR/hermes/.env"
    fi
fi

if [ ! -f "$HUB_DIR/openclaw/openclaw.json" ]; then
    if [ -f "$HUB_DIR/openclaw/openclaw.json.example" ]; then
        echo "Creating openclaw/openclaw.json from template..."
        cp "$HUB_DIR/openclaw/openclaw.json.example" "$HUB_DIR/openclaw/openclaw.json"
    fi
fi

echo "4. Testing Hermes Multi-Agent Swarm Dispatcher..."
if [ -f "$HUB_DIR/hermes/bin/hermes-dispatch" ]; then
    "$HUB_DIR/hermes/bin/hermes-dispatch" --check-all || true
fi

echo "======================================================"
echo "  ✓ Disaster Recovery Routine Finished Successfully!  "
echo "======================================================"
