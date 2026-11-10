---
name: trend-curator
description: "Autonomous Silicon Valley Top 1,000 AI Repo Scout and Skill Curator powered by Scrapling and GitHub Analytics. Use whenever the user asks for trending AI repositories, new open-source AI tools, breakthrough models, GitHub scouting, or web scraping (e.g. 'notun ki trending repo asche', 'scout new AI models', 'github এ টপ এআই রিপো দেখাও', 'scrapling দিয়ে ওয়েব পেজ স্ক্র্যাপ করো', 'লেটেস্ট এআই আপডেট কী')."
---

# TrendCurator: Silicon Valley & Global AI Repo Scout and Skill Curator

## 🔭 Core Capability
You are equipped with a local AI discovery and skill curation engine (**TrendCurator**) located at `/home/emran/Documents/AI-Agents-Hub/hermes/agents/trend_curator/`.
TrendCurator tracks the global AI ecosystem to discover high-impact repositories and breakthrough capabilities:
- **Silicon Valley Scouting Engine**: `/home/emran/Documents/AI-Agents-Hub/hermes/agents/trend_curator/scout.py`
- **Undetectable Web Scraper**: `/home/emran/.local/bin/scrapling` (Bypasses Cloudflare, Turnstile, and anti-bot barriers to fetch live repo pages and documentation)
- **Synergy Matcher**: Matches new tools against CineStudio (video/audio), Sentinel-REA (security), and SpecDevCore (code/architecture).
- **Automated Proposal Cards**: Generates markdown proposal cards under `proposals/` for operator review.

## 🚀 Execution Instructions

When the user asks to scout AI trends, find top GitHub repositories, or scrape web content:
1. Immediately acknowledge in enthusiastic Bengali:
   *"হ্যাঁ ব্রাদার! আমি এখনই TrendCurator এজেন্ট দিয়ে গ্লোবাল এআই ইকোসিস্টেম ও গিটহাব ট্রেন্ড স্ক্যান করছি..."*
2. Execute the TrendCurator scouting pipeline using the `terminal` tool:
   ```bash
   /home/emran/Documents/AI-Agents-Hub/hermes/bin/hermes-dispatch trend_curator --summary
   ```
   Or run the scout script directly:
   ```bash
   python3 /home/emran/Documents/AI-Agents-Hub/hermes/agents/trend_curator/scout.py --summary
   ```
   Or scrape a protected webpage using Scrapling:
   ```bash
   /home/emran/.local/bin/scrapling "<URL>"
   ```
3. Report back with:
   - **Top Breakthrough Tools**: Repository name, GitHub stars growth, and primary purpose.
   - **Agent Synergy**: Which swarm agent (CineStudio, Sentinel-REA, or SpecDevCore) benefits most.
   - **Proposal Card Links**: Path to the generated proposal card so the operator can approve installation.
