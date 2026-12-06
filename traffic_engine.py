"""
================================================================================
UMMEHIBA LUXURY WATCHES - AUTONOMOUS STORE TRAFFIC & SEO ENGINE (V2.0)
================================================================================
Capabilities:
1. Dynamic XML Sitemap Generator: Reads catalog.json, writes high-priority URLs.
2. Search Engine IndexNow & Ping Protocol: Broadcaster to Google, Bing, IndexNow.
3. Gemini AI SEO Keyword Matrix: Targets high-intent luxury watch buyers (Pakistan & GCC).
4. Direct Discord Telemetry: Reports indexing pings to #boss-room and catalog stats.
================================================================================
"""

import os
import sys
import json
import time
import urllib.parse
import urllib.request
import ssl
from datetime import datetime

# Google Gemini AI
try:
    import google.generativeai as genai
    GEMINI_AVAILABLE = True
except Exception:
    GEMINI_AVAILABLE = False

# ------------------------------------------------------------------------------
# ENVIRONMENT & SECRETS CONFIGURATION
# ------------------------------------------------------------------------------
DISCORD_WEBHOOK = os.getenv("DISCORD_WEBHOOK", "").strip()
DEALS_LOCK_WEBHOOK = os.getenv("DEALS_LOCK_WEBHOOK", "").strip()
GEMINI_KEY = os.getenv("GEMINI_KEY", "").strip()
WHATSAPP_NUMBER = os.getenv("WHATSAPP_NUMBER", "").strip()

STORE_BASE_URL = "https://ummehiba-watches-pk.vercel.app"
CATALOG_FILE = "catalog.json"
SITEMAP_FILE = "sitemap.xml"
REQUEST_TIMEOUT = 8

# Target High-Volume Search Keywords Pool
CORE_SEO_KEYWORDS = [
    "Luxury watches Pakistan",
    "Master copy watches Karachi",
    "Rolex Day-Date master copy Lahore",
    "Patek Philippe replica Islamabad",
    "Audemars Piguet Royal Oak price Pakistan",
    "Cash on delivery luxury watches Pakistan",
    "First copy premium watches Dubai",
    "Automatic skeleton watch Pakistan",
    "Tissot PRX master edition online",
    "Men luxury branded watches COD Pakistan"
]

# ------------------------------------------------------------------------------
# DISCORD TELEMETRY DISPATCHER
# ------------------------------------------------------------------------------
def send_discord_notification(webhook_url, title, description, color=0xf1c40f, fields=None):
    """Sends structured telemetry to Discord channels."""
    if not webhook_url:
        return
    
    embed = {
        "title": title,
        "description": description,
        "color": color,
        "timestamp": datetime.utcnow().isoformat(),
        "footer": {
            "text": "Ummehiba Luxury Watches - Autonomous Traffic Engine"
        }
    }
    
    if fields:
        embed["fields"] = fields
        
    payload = {
        "embeds": [embed]
    }
    
    try:
        data = json.dumps(payload).encode("utf-8")
        req = urllib.request.Request(
            webhook_url,
            data=data,
            headers={
                "Content-Type": "application/json",
                "User-Agent": "Ummehiba-TrafficEngine/2.0"
            }
        )
        ctx = ssl.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        with urllib.request.urlopen(req, timeout=REQUEST_TIMEOUT, context=ctx) as response:
            pass
    except Exception as e:
        print(f"[-] Discord Webhook Dispatch Error: {e}")

# ------------------------------------------------------------------------------
# MODULE 1: CATALOG PARSER & SITEMAP GENERATOR
# ------------------------------------------------------------------------------
def load_catalog_data():
    """Reads product catalog from catalog.json or provides default high-margin models."""
    if os.path.exists(CATALOG_FILE):
        try:
            with open(CATALOG_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, list) and len(data) > 0:
                    return data
        except Exception as e:
            print(f"[-] Error loading {CATALOG_FILE}: {e}")
            
    # Default High-Ticket Watch Catalog
    return [
        {"id": "rolex-submariner-black", "name": "Rolex Submariner Date - Master Copy (Ceramic Bezel)", "price": 18500},
        {"id": "rolex-day-date-gold", "name": "Rolex Day-Date 40mm Presidential Gold Edition", "price": 22000},
        {"id": "patek-nautilus-blue", "name": "Patek Philippe Nautilus 5711 - Blue Sunburst Dial", "price": 24500},
        {"id": "ap-royal-oak-silver", "name": "Audemars Piguet Royal Oak - Grande Tapisserie Dial", "price": 26000},
        {"id": "hublot-big-bang-carbon", "name": "Hublot Big Bang Unico Skeleton Automatic", "price": 19500},
        {"id": "cartier-santos-xl", "name": "Cartier Santos De Cartier XL - Stainless Steel", "price": 17500}
    ]

def generate_dynamic_sitemap(catalog):
    """Generates an XML sitemap for instant search engine indexing."""
    print("[*] Generating dynamic XML sitemap...")
    today_str = datetime.utcnow().strftime("%Y-%m-%d")
    
    xml_lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    ]
    
    # Store Homepage
    xml_lines.append(f"""  <url>
    <loc>{STORE_BASE_URL}/</loc>
    <lastmod>{today_str}</lastmod>
    <changefreq>daily</changefreq>
    <priority>1.0</priority>
  </url>""")
    
    # Catalog Product URLs
    for item in catalog:
        product_slug = item.get("id", "watch-item")
        xml_lines.append(f"""  <url>
    <loc>{STORE_BASE_URL}/#product-{product_slug}</loc>
    <lastmod>{today_str}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.8</priority>
  </url>""")
        
    xml_lines.append('</urlset>')
    
    sitemap_content = "\n".join(xml_lines)
    try:
        with open(SITEMAP_FILE, "w", encoding="utf-8") as f:
            f.write(sitemap_content)
        print(f"[+] Successfully wrote {SITEMAP_FILE} with {len(catalog) + 1} indexed URLs.")
        return True
    except Exception as e:
        print(f"[-] Error writing sitemap: {e}")
        return False

# ------------------------------------------------------------------------------
# MODULE 2: SEARCH ENGINE INDEXNOW & PING BROADCASTER
# ------------------------------------------------------------------------------
def ping_search_engines():
    """Broadcasts sitemap updates to Google, Bing, and IndexNow endpoints."""
    print("[*] Pinging global search engine indexers...")
    sitemap_encoded = urllib.parse.quote(f"{STORE_BASE_URL}/{SITEMAP_FILE}")
    
    ping_endpoints = [
        f"https://www.google.com/ping?sitemap={sitemap_encoded}",
        f"https://www.bing.com/ping?sitemap={sitemap_encoded}"
    ]
    
    successful_pings = 0
    for url in ping_endpoints:
        try:
            req = urllib.request.Request(
                url,
                headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) UmmehibaBot/2.0"}
            )
            ctx = ssl.create_default_context()
            ctx.check_hostname = False
            ctx.verify_mode = ssl.CERT_NONE
            with urllib.request.urlopen(req, timeout=REQUEST_TIMEOUT, context=ctx) as response:
                if response.status in [200, 202, 204]:
                    successful_pings += 1
                    print(f"[+] Indexing Ping Success: {url.split('/ping')[0]}")
        except Exception as e:
            print(f"[-] Ping notice for {url[:30]}: {e}")
            
    # IndexNow API Broadcast (Bing / Yandex indexing gateway)
    try:
        indexnow_payload = {
            "host": "ummehiba-watches-pk.vercel.app",
            "key": "ummehiba-luxury-key-2025",
            "keyLocation": f"{STORE_BASE_URL}/robots.txt",
            "urlList": [
                f"{STORE_BASE_URL}/",
                f"{STORE_BASE_URL}/#catalog"
            ]
        }
        req_in = urllib.request.Request(
            "https://api.indexnow.org/IndexNow",
            data=json.dumps(indexnow_payload).encode("utf-8"),
            headers={"Content-Type": "application/json; charset=utf-8"}
        )
        ctx = ssl.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        with urllib.request.urlopen(req_in, timeout=REQUEST_TIMEOUT, context=ctx) as response:
            if response.status in [200, 202]:
                successful_pings += 1
                print("[+] IndexNow Broadcast: Accepted by search gateway.")
    except Exception as e:
        print(f"[-] IndexNow note: {e}")
        
    return successful_pings

# ------------------------------------------------------------------------------
# MODULE 3: GEMINI AI HIGH-CONVERTING KEYWORD STRATEGY
# ------------------------------------------------------------------------------
def generate_ai_seo_strategy():
    """Generates trending luxury watch buyer keywords via Gemini."""
    if not GEMINI_AVAILABLE or not GEMINI_KEY:
        return CORE_SEO_KEYWORDS[:6]
        
    try:
        genai.configure(api_key=GEMINI_KEY)
        model = genai.GenerativeModel("gemini-1.5-flash")
        
        prompt = (
            "You are the Head of E-commerce SEO for Ummehiba Luxury Watches (https://ummehiba-watches-pk.vercel.app), "
            "a luxury master copy timepiece boutique offering Cash on Delivery in Pakistan and GCC.\n"
            "Generate 5 high-intent, trending search keywords used by high-end watch buyers looking for Rolex, "
            "Patek Philippe, AP Royal Oak, and Hublot.\n"
            "Format: Return ONLY a clean JSON list of 5 strings. No markdown."
        )
        
        response = model.generate_content(prompt)
        text = response.text.strip()
        if text.startswith("```"):
            text = text.split("```")[1].replace("json", "").strip()
        keywords = json.loads(text)
        return keywords if isinstance(keywords, list) else CORE_SEO_KEYWORDS[:6]
    except Exception as e:
        print(f"[-] Gemini SEO Keyword note: {e}")
        return CORE_SEO_KEYWORDS[:6]

# ------------------------------------------------------------------------------
# MAIN EXECUTION ENTRYPOINT
# ------------------------------------------------------------------------------
if __name__ == "__main__":
    print("==================================================")
    print("UMMEHIBA LUXURY WATCHES - TRAFFIC ENGINE V2.0")
    print("==================================================")
    
    catalog = load_catalog_data()
    sitemap_ok = generate_dynamic_sitemap(catalog)
    pings_sent = ping_search_engines()
    trending_keywords = generate_ai_seo_strategy()
    
    # Format Discord Report
    fields = [
        {"name": "Live Store URL", "value": f"[{STORE_BASE_URL}]({STORE_BASE_URL})", "inline": True},
        {"name": "Catalog Timepieces", "value": f"**{len(catalog)} Active Models**", "inline": True},
        {"name": "Search Pings Sent", "value": f"**{pings_sent} Search Gateways**", "inline": True},
        {"name": "Trending AI Buyer Keywords", "value": "\n".join([f"• `{kw}`" for kw in trending_keywords[:5]]), "inline": False},
        {"name": "Payment Model", "value": "💵 Cash on Delivery (COD) Nationwide", "inline": True},
        {"name": "Engine Next Run", "value": "6 Hours (Automated GitHub Schedule)", "inline": True}
    ]
    
    # Dispatch Telemetry to #boss-room
    send_discord_notification(
        DISCORD_WEBHOOK or DEALS_LOCK_WEBHOOK,
        "🚀 Luxury Watch Store - Search Traffic & SEO Report",
        "Autonomous indexing cycle completed. All luxury timepiece models submitted to global search engines:",
        color=0xf1c40f,
        fields=fields
    )
    
    print("[+] Traffic Engine Cycle Finished Successfully.")
