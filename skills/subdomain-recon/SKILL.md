---
name: subdomain-recon
description: >-
  Conducts passive reconnaissance and subdomain enumeration for an authorized target domain using public Certificate Transparency (crt.sh), DNS records, and OSINT sources. Use when the user asks to map subdomains, enumerate the asset surface of a target, or populate target scope in Caido Proxy.
---

# Subdomain Reconnaissance & Asset Surface Mapping

Use this skill to identify public subdomains and external entry points belonging to an authorized target organization.

## Methodologies

### 1. Certificate Transparency (Passive OSINT)
- Query Certificate Transparency logs via `crt.sh`:
  - `https://crt.sh/?q=%25.example.com&output=json`
- Extract unique wildcard and fully qualified domain names (`name_value` fields).
- Clean and deduplicate domain strings.

### 2. DNS Resolution & Status Verification
- For discovered hostnames, verify DNS resolution (A, CNAME, AAAA records).
- Flag potential subdomains pointing to unallocated external cloud providers (e.g., CNAME to non-existent GitHub Pages, S3 buckets, or Azure instances) for subdomain takeover assessment.

### 3. Service & Technology Identification
- Check active HTTP/HTTPS ports (80, 443, 8080, 8443) on resolved hosts.
- Inspect HTTP response headers (e.g., `Server`, `X-Powered-By`, reverse proxy headers).
- Categorize subdomains into functional roles:
  - Production web apps (e.g., `app.example.com`)
  - API gateways (e.g., `api.example.com`)
  - Development / Staging environments (e.g., `staging.example.com`, `dev-api.example.com`)
  - Admin & Internal panels (e.g., `admin.example.com`, `vpn.example.com`)

### 4. Caido Scope Integration
- Feed confirmed in-scope target domains and wildcards into Caido Proxy scope rules to ensure out-of-scope third-party traffic (analytics, CDNs) is excluded from proxy logs.
