---
name: rea-web
description: Reverse engineer web applications, JavaScript/TypeScript bundles, Electron ASARs, network traffic (HAR), and recover original developer source files from source maps.
---

# REA Web Application Reverse Engineering

Use this skill when auditing frontend web apps, inspecting saved HTTP traffic (.har, .saz), recovering original React/Next.js/Vue source code from bundles, or reverse engineering Electron apps.

## Superpowers & Engines
- **JS Bundle Analyzer**: Detects frontend frameworks (Next.js, Astro, Vite, React, Vue), 3D animation engines (Three.js, GSAP, Framer Motion), and dependencies.
- **Source Map Reconstructor**: Restores original TypeScript/JSX files, component hierarchies, and custom hooks from `.map` references.
- **Network & Traffic Capture Analyzer**: Dissects HAR captures to uncover hosting providers (Vercel, AWS, Cloudflare), backend APIs, and database endpoints (Supabase, Firebase, Sanity).
- **Electron ASAR Inspector**: Unpacks and audits Electron applications, packaged main scripts, and security fuses.

## Primary Workflows & Tools

1. **Reconstruct Source Code from Bundles**:
   - `recover_javascript_sources`: Extracts original developer files and source trees if source maps exist.
     ```bash
     rea recover-javascript-sources /path/to/extracted_bundle --format json
     ```

2. **Discover Hosting, APIs & Databases from HAR**:
   - `inspect_web_network_capture`: Reads captured `.har` traffic to identify servers, response headers, auth tokens, and GraphQL/REST endpoints.
     ```bash
     rea inspect-web-network-capture /path/to/traffic.har --format json
     ```

3. **Analyze Web App Structure**:
   - `analyze_web_bundle`: Maps dependency graphs, imported libraries, and entrypoints.
   - `trace_web_module_imports`: Traces native/bundled imports back to origin URLs and source candidates.
   - `inspect_web_event_listeners`: Audits DOM click, scroll, and animation event listeners.

4. **Electron Desktop App Audits**:
   - `inspect_electron_fuses`: Checks security flags (e.g., Node CLI inspect arguments, ASAR integrity).
   - `analyze_javascript_application`: Deep static analysis of unpackaged Electron ASARs.

## Best Practices
- When analyzing an inspiring website, save its Network HAR and JS assets from DevTools, then run `recover_javascript_sources` to check if full `.tsx` files can be recovered automatically.
