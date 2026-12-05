# B2B Website Intelligence, SEO/GEO, Shopify & Public Data — MCP & n8n Templates

Production-ready **Model Context Protocol (MCP)** configurations, **n8n / Make automation blueprints**, and **REST API** examples for B2B lead enrichment, AI-Search (GEO) auditing, Shopify store intelligence, SEC EDGAR financials, and technical SEO monitoring.

Zero headless-browser bloat • Fast async HTTP/JSON • Pay-per-event or low-cost monthly API plans.

## Live Tools & APIs

### 1. Apify Store (Pay-Per-Event & Native MCP Server)
| Tool | Best For | Pricing (PPE) | Link |
|---|---|---|---|
| **Website SEO, AI-Search (GEO), Tech Stack & DMARC Auditor** | SEO agencies, B2B lead scoring (`llms.txt`, `JSON-LD`, `GPTBot`, SSL, SPF/DMARC, sales triggers) | `$5 / 1,000 domains` | [Open on Apify](https://apify.com/tsfm/website-seo-geo-tech-auditor) |
| **Shopify Store Scraper: Products, Discounts, Stock & Apps** | E-commerce brands, competitor discount & stock monitoring, 24+ Shopify apps & ad pixels | `$0.80 / 1,000 products` | [Open on Apify](https://apify.com/tsfm/shopify-store-catalog-app-scraper) |
| **RSS, Atom & Sitemap Feed to Clean LLM Markdown** | AI Agents, RAG pipelines, daily competitor/news monitoring (`sinceDate` + token counts) | `$2 / 1,000 articles` | [Open on Apify](https://apify.com/tsfm/feed-sitemap-to-markdown) |
| **SEC EDGAR Filings, XBRL Financials & Form 4** | Equity research, quant & finance AI agents (`10-K`, `10-Q`, `8-K`, `Form 4`, Revenue, Net Income, EPS) | `$0.50 / 1,000 filings` | [Open on Apify](https://apify.com/tsfm/sec-edgar-filings-financials) |
| **Fast Broken Link, 404 & Redirect Chain Checker** | Technical SEO audits, site migration QA, bulk link checks | `$0.50 / 1,000 links` | [Open on Apify](https://apify.com/tsfm/broken-link-redirect-checker) |

### 2. Unified REST API (RapidAPI Hub — Monthly Subscriptions)
Access all 6 endpoints (`/v1/seo-geo-audit`, `/v1/tech-stack`, `/v1/domain-intel`, `/v1/shopify-store`, `/v1/sec-edgar`, `/v1/clinical-trials`) via one API key (Free tier included, Pro from `$9/month`):
- **RapidAPI Hub**: [Website SEO, GEO, Tech Stack, Domain & B2B Data API](https://rapidapi.com/rodman682262/api/website-seo-geo-tech-stack-domain-b2b-data)

## Quickstart 1: Claude Desktop / Cursor MCP Server

```json
{
  "mcpServers": {
    "tsfm-b2b-intel": {
      "command": "npx",
      "args": [
        "-y",
        "@apify/actors-mcp-server",
        "--actors",
        "tsfm/website-seo-geo-tech-auditor,tsfm/shopify-store-catalog-app-scraper,tsfm/feed-sitemap-to-markdown,tsfm/sec-edgar-filings-financials,tsfm/broken-link-redirect-checker"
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
