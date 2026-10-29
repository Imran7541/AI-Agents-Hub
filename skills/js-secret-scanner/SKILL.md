---
name: js-secret-scanner
description: >-
  Performs deep analysis on JavaScript bundles and assets captured in HTTP traffic. Extracts hardcoded API keys, environment credentials, internal endpoints, debug flags, and source-map references. Use when the user requests JavaScript file analysis, secret scanning in front-end bundles, or discovery of hidden frontend routes.
---

# JavaScript Bundle Secret & Endpoint Scanner

Use this skill to inspect client-side JavaScript assets captured by Caido or fetched during application mapping.

## Quality Standards & Verification Checklist
- [ ] All captured `.js` bundles mapped from proxy history.
- [ ] Source map links (`.js.map` or `sourceMappingURL`) identified and accessibility tested.
- [ ] Front-end framework and bundler identified (Webpack, Vite, Next.js, Rollup).
- [ ] Hardcoded configuration constants, API URLs, and environment variables extracted.
- [ ] Pattern matching for cloud and service credentials executed with false-positive filtering.
- [ ] Findings categorized and documented with file references and remediation guidance.

---

## Detailed Procedures

### 1. Script Asset Discovery & Fingerprinting
- Identify all JavaScript bundles loaded in Caido history or referenced in HTML `<script>` tags.
- Determine framework and bundle architecture:
  - **Next.js**: Look for `_next/static/chunks/pages/*`, manifest files (`_buildManifest.js`, `_ssgManifest.js`).
  - **Vite / Rollup**: Look for `assets/index-*.js`.
  - **Webpack**: Look for runtime chunks and chunk maps.

### 2. Source Map (.js.map) Analysis
- Search bundle contents for source map comments:
  - `//# sourceMappingURL=<filename>.js.map`
- Verify if the `.map` file is accessible on the web server.
- If accessible, inspect `sources` and `sourcesContent` fields to map original unminified source code, file trees, and internal component architectures.

### 3. Credential & High-Entropy String Detection
Scan script assets using targeted regex patterns:
- **Cloud Providers**:
  - AWS: `AKIA[0-9A-Z]{16}`
  - Google Cloud / Firebase: `AIza[0-9A-Za-z\\-_]{35}`
  - Azure Connection Strings: `AccountKey=[a-zA-Z0-9+/=]{88}`
- **API & Authentication Tokens**:
  - Stripe Secret Keys: `sk_live_[0-9a-zA-Z]{24}`
  - GitHub Personal Access Tokens: `ghp_[0-9a-zA-Z]{36}`
  - Slack Webhook URLs: `https://hooks.slack.com/services/T[0-9A-Z]+/B[0-9A-Z]+/[0-9a-zA-Z]+`
  - JWT Tokens: `eyJ[A-Za-z0-9_-]+\.eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+`
- **Internal Endpoints & Hosts**:
  - Staging / QA domains (`qa.`, `dev.`, `staging.`, `internal.`)
  - Admin URLs and internal service endpoints

### 4. Verification and Remediation
- Distinguish between intentionally public client keys (e.g., Google Maps API key with HTTP referrer restrictions, Stripe publishable key `pk_live_`) and true backend secrets.
- Redact sensitive token substrings in all output reports.
- Provide actionable remediation:
  - Disable production source map deployment in build configs (e.g., `productionBrowserSourceMaps: false`).
  - Migrate sensitive secrets to server-side environment variables.
  - Rotate any exposed private credentials.
