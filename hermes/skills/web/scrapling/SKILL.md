---
name: scrapling
description: "High-performance undetectable web scraping, anti-bot bypass (Cloudflare, Akamai, Turnstile), adaptive DOM tracking, and stealth browser automation with Scrapling."
argument-hint: "<url> | mcp | stealth <url>"
version: 0.5.1
---

# Scrapling Web Scraping & Stealth Automation

Use Scrapling when you need to fetch, crawl, or reverse engineer web pages that block standard HTTP requests or require headless browser execution with anti-bot evasion.

## Capabilities

1. **Stealth Fetchers:**
   - `Fetcher`: Fast HTTP client with TLS fingerprint impersonation (bypasses basic protections).
   - `StealthFetcher`: Playwright/Patchright-based browser that masks automation signatures (bypasses Cloudflare Turnstile, Datadome, Akamai).
   - `DynamicFetcher`: Standard headless browser automation for interactive DOM rendering.

2. **Adaptive Element Tracking:**
   - Automatically re-identifies elements if HTML structure changes or CSS classes are randomized.

3. **Built-in MCP Server:**
   - Execute `scrapling-mcp` for agent tool integration across Claude, Hermes, and Antigravity.

## Python Quickstart

### 1. Simple Stealth Request
```python
from scrapling import Fetcher

fetcher = Fetcher()
response = fetcher.get("https://example.com")
print(response.status)
# CSS selection with automatic readability parsing
elements = response.css("h1::text")
```

### 2. Hardened Anti-Bot Bypass
```python
from scrapling import StealthFetcher

fetcher = StealthFetcher()
# Automatically solves/waits for Turnstile challenges
response = fetcher.get("https://protected-site.com")
print(response.text)
```

## MCP Configuration

To run as an MCP server in Hermes or other agents:
```yaml
mcp_servers:
  scrapling:
    command: /home/emran/.local/bin/scrapling-mcp
```
