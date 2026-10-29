---
name: advertools
description: "Productivity, SEO, SEM, text analysis, and digital marketing tools using advertools (adv). Use when auditing robots.txt, parsing XML sitemaps, running Scrapy-based SEO crawls, analyzing web server logs (.parquet), parsing URLs, generating SEM keyword campaigns, conducting multi-lingual text and emoji mining, or checking HTTP headers."
---

# advertools: SEO, SEM & Digital Marketing Engine Standard

`advertools` (`adv`) is an industry-standard Python library and CLI designed for SEO specialists, digital marketers, and web developers to automate large-scale SEO audits, web crawling, keyword research, log analysis, and content mining.

---

## 1. Quick CLI Commands (`adv` / `advertools`)

The binaries `adv` and `advertools` are installed globally in `~/.local/bin/`.

### A. SEO Crawling & Technical Auditing
```bash
# 1. Full SEO site crawl (saves output to .jl - JSON Lines)
adv crawl https://example.com output.jl --follow-links 1

# 2. Crawl with domain restriction and custom depth
adv crawl https://example.com output.jl --allowed-domains example.com --follow-links 1

# 3. Check HTTP status codes and headers via HEAD requests
adv headers https://example.com/page-1 https://example.com/page-2 headers.jl
```

### B. Robots.txt & XML Sitemaps
```bash
# 1. Parse robots.txt to a structured table (CSV)
adv robots https://example.com/robots.txt

# 2. Parse and download an XML sitemap (including recursive sitemap index files)
adv sitemaps https://example.com/sitemap.xml -r 1
```

### C. URL Deconstruction & Auditing
```bash
# Decompose URLs into scheme, netloc, path, query params, directory depth
adv urls "https://example.com/shop/products?cat=electronics&sort=asc#reviews"
```

### D. Web Server Log File Analysis
```bash
# Parse Apache or Nginx access logs directly into high-speed compressed Parquet
adv logs access.log access.parquet errors.txt combined
# Available formats: common, combined, common_with_vhost, nginx_error, apache_error
```

### E. SEM & Paid Search Keywords Generator
```bash
# Combine products list and intent words into Google Ads match types (exact, phrase, broad)
adv semkw products.txt intent_words.txt -t exact phrase -n "Summer_Campaign"
```

### F. Text, Stopwords & Content Mining
```bash
# 1. Get stopwords for 40+ languages (e.g. bengali, english, arabic, hindi)
adv stopwords bengali
adv stopwords english

# 2. Calculate word & n-gram frequency across documents
adv wordfreq sample_text.txt --phrase-len 2

# 3. Extract hashtags, mentions, and emojis
adv extract mentions tweets.txt
adv extract hashtags tweets.txt
adv extract emoji tweets.txt

# 4. Search emojis by pattern
adv emoji "flag"
```

---

## 2. Python API Usage (`import advertools as adv`)

For advanced custom workflows, run with `uv run --with advertools python3` or within any Python script:

### A. Full SEO Crawling with Scrapy
```python
import advertools as adv
import pandas as pd

# Crawl site and extract title, h1-h6, meta description, schema, canonical, status codes
adv.crawl(
    'https://example.com',
    'crawl_output.jl',
    follow_links=True,
    custom_settings={'DEPTH_LIMIT': 3, 'CLOSESPIDER_PAGECOUNT': 100}
)

# Read and analyze crawl results
crawl_df = pd.read_json('crawl_output.jl', lines=True)
print(crawl_df[['url', 'status', 'title', 'meta_desc', 'h1']].head())
```

### B. Robots.txt Permission Testing
```python
import advertools as adv

# Convert robots.txt to DataFrame
robots_df = adv.robotstxt_to_df('https://example.com/robots.txt')

# Check if a user-agent can fetch a specific URL
can_fetch = adv.robotstxt_test(
    'https://example.com/robots.txt',
    user_agents=['Googlebot', 'Bingbot'],
    urls=['https://example.com/admin', 'https://example.com/public']
)
print(can_fetch)
```

### C. XML Sitemaps Analysis
```python
import advertools as adv

# Download recursive sitemap index into DataFrame
sitemap_df = adv.sitemap_to_df('https://example.com/sitemap.xml')
print(f"Total indexed URLs: {len(sitemap_df)}")
print(sitemap_df.columns) # loc, lastmod, changefreq, priority
```

### D. URL Parsing & Parameter Audit
```python
import advertools as adv

urls = [
    'https://example.com/course/math?utm_source=fb&batch=2026',
    'https://example.com/career/jobs?role=engineer&loc=dhaka'
]
url_df = adv.url_to_df(urls)
print(url_df[['scheme', 'netloc', 'dir_1', 'dir_2', 'query_utm_source', 'query_batch']])
```

### E. SEM PPC Campaign Keyword Matrix
```python
import advertools as adv

products = ['hsc math course', 'spoken english course', 'ielts prep']
words = ['buy', 'admission', 'online class', 'price']

kw_df = adv.kw_generate(
    products=products,
    words=words,
    match_types=['exact', 'phrase', 'modified'],
    campaign_name='Course_Admissions_2026'
)
print(kw_df.head(10))
```

---

## 3. SEO Audit Checklist with advertools

1. **Broken Links & Status Codes:** Crawl the site and filter `status != 200` to catch 404s and 500s.
2. **Missing Meta Tags:** Filter `crawl_df[crawl_df['meta_desc'].isna()]` and `crawl_df[crawl_df['title'].isna()]`.
3. **Duplicate H1s:** Group by `h1` to detect duplicate content.
4. **Thin Content:** Check `body_text` length and word counts using `adv.wordfreq`.
5. **Canonical Consistency:** Ensure `canonical` column matches `url`.
