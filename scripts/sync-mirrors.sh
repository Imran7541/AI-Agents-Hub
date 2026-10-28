#!/usr/bin/env bash
# Dual-Remote Disaster Recovery Git Synchronization Script
set -euo pipefail

HUB_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$HUB_DIR"

echo "=================================================="
echo "  AI Agents Hub: Disaster Recovery Git Mirroring  "
echo "=================================================="

# Check for uncommitted changes
if ! git diff-index --quiet HEAD -- 2>/dev/null; then
    echo "⚠️ Warning: You have uncommitted changes in your working tree."
fi

# Push to primary (GitHub)
if git remote get-url origin >/dev/null 2>&1; then
    echo "🚀 Pushing to Primary Remote (origin)..."
    git push origin --all
    git push origin --tags
    echo "✓ Primary push complete."
else
    echo "ℹ️  'origin' remote not configured yet. Add with: git remote add origin <github-repo-url>"
fi

# Push to backup mirror (GitLab/Bitbucket)
if git remote get-url backup >/dev/null 2>&1; then
    echo "🛡️ Pushing to Disaster Recovery Mirror (backup)..."
    git push backup --all
    git push backup --tags
    echo "✓ Backup mirror push complete."
else
    echo "ℹ️  'backup' remote not configured yet. Add with: git remote add backup <gitlab-or-bitbucket-url>"
fi

echo "=================================================="
echo "  Synchronization Routine Finished Successfully   "
echo "=================================================="
