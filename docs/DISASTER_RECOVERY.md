# Disaster Recovery & Anti-Fragility Runbook

This guide ensures that even if GitHub bans your account, Railway suspends a project, or your local machine crashes, all your AI agents and configurations can be restored in under 5 minutes.

---

## 1. Multi-Cloud Failover Topology
- **Primary Hosting:** Railway (`railway.json` deploying Docker container 24/7).
- **Secondary Standby:** Render (`render.yaml` blueprint with autoscaling/failover).
- **Frontend Dashboard:** Vercel (`vercel.json` deployed to global edge).

If Railway experiences downtime:
1. Open Render Dashboard and trigger **Deploy Latest Commit**.
2. Update your frontend environment variable `NEXT_PUBLIC_GATEWAY_URL` in Vercel to point to Render's URL.
3. System is back online with zero code changes required.

---

## 2. Dual Git Mirror Setup
To protect against GitHub account lockout:
1. Create a private repository on **GitHub** (e.g. `github.com/your-user/ai-agents-hub`).
2. Create an identical private repository on **GitLab** (e.g. `gitlab.com/your-user/ai-agents-hub`).
3. Connect both remotes locally:
   ```bash
   cd ~/Documents/AI-Agents-Hub
   git remote add origin git@github.com:your-user/ai-agents-hub.git
   git remote add backup git@gitlab.com:your-user/ai-agents-hub.git
   ```
4. Push to both with one command:
   ```bash
   ./scripts/sync-mirrors.sh
   ```

---

## 3. Local Machine Crash Recovery
If you switch to a brand new computer:
1. Clone the repository from either GitHub or GitLab:
   ```bash
   git clone git@gitlab.com:your-user/ai-agents-hub.git ~/Documents/AI-Agents-Hub
   cd ~/Documents/AI-Agents-Hub
   ```
2. Re-establish home symlinks:
   ```bash
   ln -s ~/Documents/AI-Agents-Hub/hermes ~/.hermes
   ln -s ~/Documents/AI-Agents-Hub/openclaw ~/.openclaw
   ln -s ~/Documents/AI-Agents-Hub/claude ~/.claude
   ln -s ~/Documents/AI-Agents-Hub/strix ~/Strix
   ln -s ~/Documents/AI-Agents-Hub/strix-config ~/.strix
   ```
3. Populate secrets from your password manager into `.env` (using `.env.example` as guide).
4. Run agent status commands:
   ```bash
   hermes status
   openclaw status
   claude --version
   strix --version
   ```
