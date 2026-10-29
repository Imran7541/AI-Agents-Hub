---
name: lighthouse
description: "Audit web performance, accessibility, SEO, best practices, and Core Web Vitals (FCP, LCP, CLS, TBT) using Google Lighthouse (v13.5+). Use when user asks to analyze page speed, run lighthouse, audit web performance, test accessibility, diagnose slow loading, or optimize web apps."
---

# Google Lighthouse Performance & Web Quality Audit Standard

This skill governs the automated auditing, performance profiling, and optimization of web applications using **Google Lighthouse** (v13.5+).

---

## 1. Quick Audit Commands

The system has a built-in automated CLI runner: `lh-audit` (and raw `lighthouse`).

### Audit a Local Server (e.g. Next.js, Vite, React)
```bash
# Run on port or URL (defaults to mobile form-factor)
lh-audit http://localhost:3000
# Or simply pass the port:
lh-audit 3001
```

### Audit Desktop Form-Factor
```bash
lh-audit http://localhost:3000 --desktop
```

### Audit a Production URL
```bash
lh-audit https://mysite.com --desktop
```

### Raw Headless CLI Command
```bash
lighthouse "https://mysite.com" \
  --chrome-flags="--headless=new --no-sandbox" \
  --no-enable-error-reporting \
  --output=html --output=json \
  --output-path="./lighthouse-reports/audit-result" \
  --only-categories=performance,accessibility,best-practices,seo
```

---

## 2. Key Metrics & Core Web Vitals (CWV)

When analyzing Lighthouse reports, focus on the following targets:

| Metric | Target (Good) | Description | Common Optimization |
|---|---|---|---|
| **LCP (Largest Contentful Paint)** | `< 2.5s` | Time until the main hero image or block of text renders. | Preload hero image (`<link rel="preload">`), optimize server response (TTFB), CDN caching. |
| **FCP (First Contentful Paint)** | `< 1.8s` | Time until first text, image, or canvas element is painted. | Eliminate render-blocking CSS/JS, use `font-display: swap`. |
| **CLS (Cumulative Layout Shift)** | `< 0.1` | Visual stability of the page layout during load. | Explicit `width` & `height` attributes on `<img>` and video, reserve space for dynamic ads. |
| **TBT (Total Blocking Time)** | `< 200ms` | Time between FCP and TTI where the main thread was blocked. | Split large JavaScript bundles, defer non-critical scripts (`defer`/`async`), minimize third-party tags. |
| **Speed Index** | `< 3.4s` | How quickly contents of a page are visually populated. | Minify CSS/JS, compress images with modern formats (AVIF, WebP). |

---

## 3. Optimization Playbook by Category

### A. Performance Optimization
1. **Images & Media:**
   - Use Next.js `<Image>` or modern formats (`.webp`, `.avif`).
   - Add `loading="lazy"` to below-the-fold images.
   - Set explicit aspect ratio or `width`/`height` to avoid CLS.
2. **Scripts & Third-Party Code:**
   - Defer analytics or non-critical scripts (`next/script` with `strategy="lazyOnload"`).
   - Use code-splitting and dynamic imports (`React.lazy` or `next/dynamic`).
3. **Fonts:**
   - Add `font-display: swap` to `@font-face` or `next/font`.
   - Preconnect to font domains (`<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>`).

### B. Accessibility (a11y)
1. **Color Contrast:** Minimum 4.5:1 ratio for body text, 3:1 for large text and icons.
2. **Interactive Elements:** Ensure buttons have visible text or `aria-label`.
3. **Document Structure:** Exactly one `<h1>` per page, hierarchical heading sequence (`h1` -> `h2` -> `h3`).
4. **Form Labels:** Every `<input>`, `<select>`, and `<textarea>` must have an associated `<label>` or `aria-label`.

### C. SEO & Meta
1. **Title & Description:** `<title>` and `<meta name="description">` must be present and descriptive.
2. **Viewport:** `<meta name="viewport" content="width=device-width, initial-scale=1">`.
3. **Robots & Canonical:** Provide valid canonical URLs and `robots.txt`.

---

## 4. Reports Directory

All audit reports are automatically saved under `./lighthouse-reports/`:
- `<slug>_<timestamp>.report.html`: Open in any browser for interactive audit details, filmstrip screenshots, and visual diagnostics.
- `<slug>_<timestamp>.report.json`: Full machine-readable audit data.
