"""TSFM B2B Web Intelligence MCP Server (stdio).

Exposes 9 live B2B Apify Actors (SEO/GEO Audit, Tech Stack, Shopify Store Catalog,
Domain RDAP/DMARC, RSS/Sitemap to Markdown, Broken Links, SEC EDGAR, UK Companies House,
and NIH ClinicalTrials) as clean MCP tools for Claude Desktop, Cursor, and AI agents.
"""

from __future__ import annotations

import json
import os
import sys
from typing import Any

import httpx

APIFY_API = "https://api.apify.com/v2"

TOOLS: list[dict[str, Any]] = [
    {
        "name": "audit_website_seo_geo",
        "actor": "tsfm~website-seo-geo-tech-auditor",
        "description": "Audit website Technical SEO (0-100), AI-Search GEO (JSON-LD, llms.txt, GPTBot/ClaudeBot), 60+ Tech Stack, SSL & MX/SPF/DMARC.",
        "inputSchema": {
            "type": "object",
            "properties": {"urls": {"type": "array", "items": {"type": "string"}, "description": "Website URLs or domains to audit"}},
            "required": ["urls"],
        },
    },
    {
        "name": "detect_tech_stack",
        "actor": "tsfm~website-tech-stack-detector",
        "description": "Detect 85+ technologies, CMS, e-commerce platforms, analytics & ad pixels (Meta, TikTok, LinkedIn) on any website.",
        "inputSchema": {
            "type": "object",
            "properties": {"urls": {"type": "array", "items": {"type": "string"}}},
            "required": ["urls"],
        },
    },
    {
        "name": "scrape_shopify_store",
        "actor": "tsfm~shopify-store-catalog-app-scraper",
        "description": "Extract Shopify products, prices, discount %, variant SKUs, stock availability, ad pixels & 24+ installed Shopify apps.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "storeUrls": {"type": "array", "items": {"type": "string"}},
                "maxProductsPerStore": {"type": "integer", "default": 20},
            },
            "required": ["storeUrls"],
        },
    },
    {
        "name": "lookup_domain_whois_dmarc",
        "actor": "tsfm~domain-whois-dns-email-intel",
        "description": "Lookup official ICANN RDAP registrar, domain age, expiry, DNS records, email provider (Google/M365), SPF & DMARC.",
        "inputSchema": {
            "type": "object",
            "properties": {"domains": {"type": "array", "items": {"type": "string"}}},
            "required": ["domains"],
        },
    },
    {
        "name": "extract_feed_to_markdown",
        "actor": "tsfm~feed-sitemap-to-markdown",
        "description": "Extract clean, boilerplate-free LLM Markdown from RSS/Atom feeds, XML sitemaps, or article URLs with token estimates.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "sourceUrls": {"type": "array", "items": {"type": "string"}},
                "maxItemsPerSource": {"type": "integer", "default": 5},
            },
            "required": ["sourceUrls"],
        },
    },
    {
        "name": "check_broken_links",
        "actor": "tsfm~broken-link-redirect-checker",
        "description": "Scan webpages for 404/5xx dead links, redirect chains, anchor text, and response timing.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "startUrls": {"type": "array", "items": {"type": "string"}},
                "maxLinksPerPage": {"type": "integer", "default": 50},
            },
            "required": ["startUrls"],
        },
    },
    {
        "name": "fetch_sec_edgar",
        "actor": "tsfm~sec-edgar-filings-financials",
        "description": "Query official SEC EDGAR filings (10-K, 10-Q, 8-K, Form 4) and normalized XBRL financials (Revenue, Net Income, EPS).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "tickersOrCiks": {"type": "array", "items": {"type": "string"}},
                "maxFilingsPerCompany": {"type": "integer", "default": 10},
            },
            "required": ["tickersOrCiks"],
        },
    },
    {
        "name": "search_uk_companies_house",
        "actor": "tsfm~uk-companies-house-scraper",
        "description": "Extract UK company profiles, SIC codes, status, accounts due dates & active officers from official Companies House.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "queries": {"type": "array", "items": {"type": "string"}},
                "maxResultsPerQuery": {"type": "integer", "default": 5},
            },
            "required": ["queries"],
        },
    },
    {
        "name": "search_clinical_trials",
        "actor": "tsfm~clinical-trials-scraper-api",
        "description": "Search official NIH ClinicalTrials.gov v2 studies by condition, drug, sponsor & recruiting status.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "condition": {"type": "string", "default": "oncology"},
                "maxStudies": {"type": "integer", "default": 10},
            },
        },
    },
]

TOOL_MAP = {t["name"]: t for t in TOOLS}


def call_apify_actor(actor_slug: str, arguments: dict[str, Any]) -> Any:
    token = os.environ.get("APIFY_TOKEN", "").strip()
    if not token:
        raise RuntimeError("APIFY_TOKEN environment variable is required. Get a free token at https://console.apify.com")
    url = f"{APIFY_API}/acts/{actor_slug}/run-sync-get-dataset-items"
    resp = httpx.post(url, params={"token": token}, json=arguments, timeout=120.0)
    resp.raise_for_status()
    return resp.json()


def _send(msg: dict[str, Any]) -> None:
    sys.stdout.write(json.dumps(msg, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def main() -> None:
    """Minimal JSON-RPC 2.0 MCP stdio server (zero heavy framework dependencies)."""
    for raw_line in sys.stdin:
        line = raw_line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except Exception:
            continue
        req_id = req.get("id")
        method = req.get("method")
        params = req.get("params") or {}

        if method == "initialize":
            _send({
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "protocolVersion": "2024-11-05",
                    "capabilities": {"tools": {}},
                    "serverInfo": {"name": "tsfm-b2b-web-intel-mcp", "version": "1.0.0"},
                },
            })
        elif method == "notifications/initialized":
            continue
        elif method == "tools/list":
            _send({
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "tools": [
                        {"name": t["name"], "description": t["description"], "inputSchema": t["inputSchema"]}
                        for t in TOOLS
                    ]
                },
            })
        elif method == "tools/call":
            tname = params.get("name")
            args = params.get("arguments") or {}
            spec = TOOL_MAP.get(tname)
            if not spec:
                _send({"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": f"Unknown tool: {tname}"}})
                continue
            try:
                data = call_apify_actor(spec["actor"], args)
                _send({
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "result": {"content": [{"type": "text", "text": json.dumps(data, ensure_ascii=False, indent=2)}]},
                })
            except Exception as exc:
                _send({
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "result": {"isError": True, "content": [{"type": "text", "text": f"Error: {exc}"}]},
                })
        elif req_id is not None:
            _send({"jsonrpc": "2.0", "id": req_id, "result": {}})


if __name__ == "__main__":
    main()
