# B2B Website Intelligence, SEO/GEO, Shopify, SEC EDGAR & Public Data — MCP & n8n Templates

Production-ready **Model Context Protocol (MCP)** server (`server.py` + `Dockerfile`), **n8n / Make automation blueprints**, and **REST API** examples across **9 live Apify Actors** and **9 live RapidAPI Hub subscriptions** (18 live endpoints) — built for B2B lead enrichment, AI-Search (GEO) auditing, Shopify store intelligence, SEC EDGAR financials, UK Companies House, ClinicalTrials, and technical SEO monitoring.

Zero headless-browser bloat • Fast async HTTP/JSON • Pay-per-event or low-cost monthly API plans.

---

## 1. Live Apify Store Actors (Pay-Per-Event & Native MCP Server)

| Tool | Best For | Pricing (PPE) | Store Link |
|---|---|---|---|
| **Website SEO, AI-Search (GEO), Tech Stack & DMARC Auditor** | SEO agencies, B2B lead scoring (`llms.txt`, `JSON-LD`, `GPTBot`, SSL, SPF/DMARC, sales triggers) | `$5 / 1,000 domains` | [Open on Apify](https://apify.com/tsfm/website-seo-geo-tech-auditor) |
| **Website Tech Stack & Pixel Detector (85+ Techs)** | Fast BuiltWith alternative (CMS, E-commerce, Frameworks, Meta/TikTok/LinkedIn pixels) | `$1 / 1,000 sites` | [Open on Apify](https://apify.com/tsfm/website-tech-stack-detector) |
| **Shopify Store Scraper: Products, Discounts, Stock & Apps** | E-commerce brands, competitor discount & stock monitoring, 24+ Shopify apps & ad pixels | `$0.80 / 1,000 products` | [Open on Apify](https://apify.com/tsfm/shopify-store-catalog-app-scraper) |
| **Bulk Domain WHOIS/RDAP, DNS, DMARC & Email Provider** | ICANN RDAP registrar, domain age, expiry, A/MX/NS/CAA, Google/M365, SPF & DMARC | `$2 / 1,000 domains` | [Open on Apify](https://apify.com/tsfm/domain-whois-dns-email-intel) |
| **RSS, Atom & Sitemap Feed to Clean LLM Markdown** | AI Agents, RAG pipelines, daily competitor/news monitoring (`sinceDate` + token counts) | `$2 / 1,000 articles` | [Open on Apify](https://apify.com/tsfm/feed-sitemap-to-markdown) |
| **Fast Broken Link, 404 & Redirect Chain Checker** | Technical SEO audits, site migration QA, bulk internal/external link checks | `$0.50 / 1,000 links` | [Open on Apify](https://apify.com/tsfm/broken-link-redirect-checker) |
| **SEC EDGAR Filings, XBRL Financials & Form 4** | Equity research, quant & finance AI agents (`10-K`, `10-Q`, `8-K`, `Form 4`, Revenue, EPS) | `$0.50 / 1,000 filings` | [Open on Apify](https://apify.com/tsfm/sec-edgar-filings-financials) |
| **UK Companies House Scraper: Companies, SIC & Officers** | UK B2B sales, KYC/compliance, SIC codes, accounts due dates & active directors | `$2 / 1,000 companies` | [Open on Apify](https://apify.com/tsfm/uk-companies-house-scraper) |
| **ClinicalTrials.gov Studies, Sponsors & Phases API** | Biotech competitive intel, pharma BD, CRO prospecting (official NIH v2 API) | `$1 / 1,000 studies` | [Open on Apify](https://apify.com/tsfm/clinical-trials-scraper-api) |

---

## 2. Live RapidAPI Hub Subscriptions (9 Monthly REST APIs — Free Tier Included)

| API Listing | Category | Plans | RapidAPI Link |
|---|---|---|---|
| **Website SEO, GEO, Tech Stack, Domain & B2B Data (All-in-One)** | Data | `$0 / $9 / $29 / $99` | [Open on RapidAPI](https://rapidapi.com/rodman682262/api/website-seo-geo-tech-stack-domain-b2b-data) |
| **Shopify Store Catalog, Discounts & Apps** | eCommerce | `$0 / $9 / $29 / $99` | [Open on RapidAPI](https://rapidapi.com/rodman682262/api/shopify-store-catalog-discounts-apps) |
| **SEC EDGAR XBRL Financials & Form 4 Filings** | Finance | `$0 / $9 / $29 / $99` | [Open on RapidAPI](https://rapidapi.com/rodman682262/api/sec-edgar-xbrl-financials-form-4-filings) |
| **Website Tech Stack, Ad Pixels & DMARC Intel** | Tools | `$0 / $9 / $29 / $99` | [Open on RapidAPI](https://rapidapi.com/rodman682262/api/website-tech-stack-ad-pixels-dmarc-intel) |
| **RSS, Atom & Sitemap to Clean LLM Markdown API** | AI / ML | `$0 / $9 / $29 / $99` | [Open on RapidAPI](https://rapidapi.com/rodman682262/api/rss-atom-sitemap-to-clean-llm-markdown-api) |
| **Fast Broken Link, 404 & Redirect Chain Checker** | Tools | `$0 / $9 / $29 / $99` | [Open on RapidAPI](https://rapidapi.com/rodman682262/api/fast-broken-link-404-redirect-chain-checker) |
| **UK Companies House Register & Active Officers** | Business | `$0 / $9 / $29 / $99` | [Open on RapidAPI](https://rapidapi.com/rodman682262/api/uk-companies-house-register-active-officers) |
| **Domain WHOIS, RDAP, DNS, SSL & DMARC Email Intel** | Cybersecurity | `$0 / $9 / $29 / $99` | [Open on RapidAPI](https://rapidapi.com/rodman682262/api/domain-whois-rdap-dns-ssl-dmarc-email-intel) |
| **ClinicalTrials.gov Studies, Pharma & Biotech API** | Medical | `$0 / $9 / $29 / $99` | [Open on RapidAPI](https://rapidapi.com/rodman682262/api/clinicaltrials-gov-studies-pharma-biotech-api) |

---

## Quickstart 1: Claude Desktop / Cursor MCP Server (All 9 Actors)

```json
{
  "mcpServers": {
    "tsfm-b2b-intel": {
      "command": "npx",
      "args": [
        "-y",
        "@apify/actors-mcp-server",
        "--actors",
        "tsfm/website-seo-geo-tech-auditor,tsfm/website-tech-stack-detector,tsfm/shopify-store-catalog-app-scraper,tsfm/domain-whois-dns-email-intel,tsfm/feed-sitemap-to-markdown,tsfm/broken-link-redirect-checker,tsfm/sec-edgar-filings-financials,tsfm/uk-companies-house-scraper,tsfm/clinical-trials-scraper-api"
      ],
      "env": {
        "APIFY_TOKEN": "<YOUR_APIFY_TOKEN>"
      }
    }
  }
}
```

## Quickstart 2: RapidAPI Python Example

```python
import httpx

url = "https://website-seo-geo-tech-stack-domain-b2b-data.p.rapidapi.com/v1/seo-geo-audit"
headers = {
    "x-rapidapi-key": "<YOUR_RAPIDAPI_KEY>",
    "x-rapidapi-host": "website-seo-geo-tech-stack-domain-b2b-data.p.rapidapi.com",
}
resp = httpx.get(url, params={"url": "stripe.com"}, headers=headers, timeout=20)
print(resp.json())
```

## Quickstart 3: High-ROI n8n / Make Automation Recipes

1. **Automated B2B Agency Lead Qualification**: Trigger on new prospect domain → call `tsfm/website-seo-geo-tech-auditor` → filter missing DMARC or JSON-LD → inject `sales_pitch_triggers` into CRM.
2. **Daily Shopify Competitor Discount & Stock Alert**: Daily schedule → call `tsfm/shopify-store-catalog-app-scraper` → alert Slack/Email when `on_sale == true` or `in_stock == false`.
3. **AI Research & SEC Filing Digest**: Daily schedule → call `tsfm/feed-sitemap-to-markdown` (`sinceDate`) + `tsfm/sec-edgar-filings-financials` → summarize in LLM.
