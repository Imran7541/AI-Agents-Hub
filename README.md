# AI Agents Hub

Centralized, multi-agent management hub and disaster-recovery deployment suite for:
- **Hermes Agent** (Autonomous multi-model agent with Discord gateway)
- **OpenClaw** (Autonomous engineering agent & tool harness)
- **Claude Code** (Anthropic terminal engineering agent)
- **Strix** (Multi-agent cybersecurity penetration testing framework)

## Directory Structure
```text
AI-Agents-Hub/
├── hermes/              # Hermes agent root (symlinked to ~/.hermes)
├── openclaw/            # OpenClaw agent root (symlinked to ~/.openclaw)
├── claude/              # Claude Code assets (symlinked to ~/.claude)
├── strix/               # Strix agent repo (symlinked to ~/Strix)
├── strix-config/        # Strix user configs (symlinked to ~/.strix)
├── docker/              # Dockerfiles for Railway & Render persistent containers
├── scripts/             # Disaster recovery & mirror synchronization scripts
├── docs/                # Architecture & runbooks
├── railway.json         # Railway primary PaaS container deployment
├── render.yaml          # Render secondary PaaS container failover
├── vercel.json          # Vercel serverless dashboard edge deployment
└── .env.example         # Environment template
```

## CLI Symlink Verification
Every agent CLI interacts seamlessly with these directories via home symlinks:
- `hermes status`
- `openclaw status`
- `claude --version`
- `strix --version`
