---
name: kaido-recon-agent
description: >-
  Analyzes captured HTTP traffic in Caido Proxy, extracts API routes and parameters, scans responses for exposed secrets, and constructs Replay tabs for security testing. Use when the user wants to perform web application reconnaissance, review proxy logs, discover hidden endpoints, or inspect traffic captured during browsing sessions.
---

# Kaido Proxy Reconnaissance & Endpoint Discovery Skill

Use this skill to systematically inspect HTTP traffic captured by Caido Proxy, map web application endpoints, and catalog potential configuration anomalies.

## Prerequisites
- Caido Proxy running locally (`http://127.0.0.1:8080`).
- Target browser traffic proxied through Caido with CA certificate installed.
- Caido MCP server connected in Antigravity.

## Quality Standards & Anti-Completion Bias Checklist
Before concluding analysis, verify every stage in this checklist:
- [ ] In-Scope Host Filtering confirmed (exclude 3rd-party tracking, analytics, CDNs).
- [ ] Initial SPA Pre-Redirect calls inspected (pre-authentication network requests).
- [ ] JavaScript bundles parsed and cross-referenced with recorded HTTP paths.
- [ ] Response status distribution analyzed (`200`, `302/307`, `401`, `403`, `500`).
- [ ] Discovered endpoints categorized by resource entity and framework type.
- [ ] All high-interest endpoints documented with method, headers, and observation notes.

---

## Workflow Steps

### 1. In-Scope Traffic Filtering (HTTPQL)
- Query Caido HTTP history using structured HTTPQL filters:
  - Focus on target scope: `req.host.eq:"target.com"`
  - Identify JSON/API responses: `resp.header["content-type"].cont:"json"`
  - Identify static scripts: `req.path.cont:".js"`
- Exclude third-party noise (Google Analytics, Sentry, Cloudflare telemetry).

### 2. SPA Pre-Redirect Call Auditing
- In Single Page Applications (Next.js, React, Vue), analyze traffic occurring immediately before identity provider redirects (e.g., Okta, Auth0, Cognito).
- Check whether unauthenticated configuration endpoints (e.g., `/api/config`, `/api/bootstrap`, `/api/me`) expose internal server URLs, client secrets, or debug flags prior to redirect completion.

### 3. API & Route Discovery
- Parse JavaScript and JSON payloads to extract REST, GraphQL, or RPC endpoints.
- Group endpoints by entity:
  - User & Profile routes (`/api/v1/user/*`, `/api/v1/account/*`)
  - Administrative & Settings routes (`/api/admin/*`, `/api/internal/*`)
  - Integration & Webhook handlers (`/api/webhook/*`, `/api/callback/*`)
- Document HTTP method support (`GET`, `POST`, `PUT`, `DELETE`, `OPTIONS`).

### 4. Sensitive Data & Header Review
- Inspect response headers and bodies for inadvertently exposed values:
  - Third-party API keys (cloud credentials, payment gateways, messaging tokens).
  - Development artifacts (source map references, stack traces, internal IP addresses).
  - PII (unmasked customer records, email addresses, internal user IDs).

### 5. Replay Session Organization & Reporting
- Organize key endpoints into Caido Replay tabs or collections for auditability.
- Produce a structured markdown summary containing:
  - Endpoint path & HTTP method
  - Authentication requirement
  - Observed parameters & data schema
  - Notable findings or architecture observations
