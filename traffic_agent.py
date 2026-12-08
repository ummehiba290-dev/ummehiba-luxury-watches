import os
import requests
import json
import random
import html
from datetime import datetime

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
DISCORD_WEBHOOK = os.getenv("DISCORD_WEBHOOK")
SITE_URL = "https://ummehiba-watches-pk.vercel.app"

# High-Intent Pakistani Buying Keywords
CITIES = ["Karachi", "Lahore", "Islamabad", "Rawalpindi", "Faisalabad", "Multan", "Peshawar"]
WATCH_TOPICS = [
    "best gents watches cash on delivery",
    "mens luxury chronograph watch price",
    "budget watches under 3000 pkr",
    "wedding gift watch set for couple",
    "black minimalist watch for men"
]

def generate_seo_article():
    """Generates an SEO-optimized landing page for Pakistani buyers using Gemini"""
    city = random.choice(CITIES)
    topic = random.choice(WATCH_TOPICS)
    target_kw = f"{topic} in {city}"
    
    print(f"[*] Generating SEO Traffic Page for: {target_kw}")
    
    prompt = f"""
    Write a high-converting, SEO-optimized e-commerce buying guide page in clean HTML.
    Target Audience: Pakistani buyers in {city} researching wristwatches.
    Target Keyword: '{target_kw}'
    
    Must Include:
    - <h1> with target keyword.
    - Do not claim free delivery, Cash on Delivery, warranty, water resistance, parcel inspection, or other policies unless confirmed in supplied product data.
    - Keep all product specifications and policies factual; tell readers to confirm availability, delivery charges, and payment options.
    - A clear Call to Action (CTA) button linking back to '{SITE_URL}' with text 'Browse Full Catalog & Order on WhatsApp'.
    - Clean inline CSS styling (dark luxury theme: black #07090e background, gold #e5b95f accents).
    
    Return plain text only, with short headings and paragraphs. Do not return HTML, scripts, links, or markdown code fences.
    """
    
    if not GEMINI_API_KEY:
        print("[!] GEMINI_API_KEY not found. Skipping AI generation.")
        return None, None
        
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={GEMINI_API_KEY}"
    payload = {"contents": [{"parts": [{"text": prompt}]}]}
    
    try:
        res = requests.post(url, json=payload, timeout=30)
        data = res.json()
        html_body = data['candidates'][0]['content']['parts'][0]['text']
        html_body = html.escape(html_body.strip())
        html_body = "".join(f"<p>{line}</p>" for line in html_body.splitlines() if line.strip())
        
        slug = target_kw.lower().replace(" ", "-") + ".html"
        full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{target_kw.title()} | Ummehiba Luxury Watches</title>
    <meta name="description" content="Explore wristwatch options for {city}. Confirm stock, delivery charges and payment terms before ordering.">
    <style>
        body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; background-color: #07090e; color: #f0f3f8; padding: 25px; line-height: 1.7; }}
        .container {{ max-width: 800px; margin: 0 auto; background: #0f141c; padding: 35px; border-radius: 12px; border: 1px solid #1f2735; }}
        h1 {{ color: #e5b95f; font-size: 26px; margin-bottom: 20px; }}
        h2 {{ color: #ffffff; font-size: 20px; margin-top: 25px; }}
        p {{ margin-bottom: 16px; color: #9ba7b7; }}
        .btn {{ display: inline-block; background: #e5b95f; color: #07090e; padding: 14px 28px; text-decoration: none; font-weight: bold; border-radius: 6px; margin-top: 20px; text-transform: uppercase; }}
        .btn:hover {{ background: #f3cc7a; }}
        .trust-box {{ background: #07090e; border-left: 4px solid #e5b95f; padding: 15px; margin: 20px 0; }}
    </style>
</head>
<body>
    <div class="container">
        {html_body}
        <br>
        <div style="text-align: center;">
            <a href="{SITE_URL}" class="btn">View All Luxury Watches & Order via COD</a>
        </div>
    </div>
</body>
</html>"""
        return slug, full_html
    except Exception as e:
        print(f"[!] SEO page generation failed ({type(e).__name__}).")
        return None, None

def ping_search_engines(new_url):
    """Submit a new page to IndexNow when configured; indexing is not guaranteed"""
    print(f"[*] Submitting new URL for discovery: {new_url}")
    # Keep the public IndexNow verification key configurable outside source code.
    indexnow_key = os.getenv("INDEXNOW_KEY", "").strip()
    if not indexnow_key:
        print("[!] INDEXNOW_KEY is not configured; skipping IndexNow submission.")
        return

    try:
        from urllib.parse import urlparse
        parsed = urlparse(SITE_URL)
        indexnow_payload = {
            "host": parsed.netloc,
            "key": indexnow_key,
            "keyLocation": f"{SITE_URL}/{indexnow_key}.txt",
            "urlList": [new_url]
        }
        res = requests.post("https://api.indexnow.org/indexnow", json=indexnow_payload, timeout=10)
        print(f"[*] IndexNow submission response: HTTP {res.status_code}. Indexing is not guaranteed.")
    except Exception as e:
        print(f"[!] IndexNow submission failed ({type(e).__name__}).")

def notify_discord(target_kw, page_url):
    """Notify Discord when a new SEO page is generated"""
    if not DISCORD_WEBHOOK:
        return
    payload = {
        "content": f"🚀 **REAL TRAFFIC AGENT DEPLOYED NEW PAGE**\n"
                   f"🎯 **Target Keyword:** `{target_kw}`\n"
                   f"🌐 **New page URL:** {page_url}\n"
                   f"⚡ *Submitted for discovery where configured; indexing and ranking are not guaranteed.*"
    }
    try:
        requests.post(DISCORD_WEBHOOK, json=payload, timeout=10)
    except Exception as e:
        print(f"[!] Discord notification failed ({type(e).__name__}).")

if __name__ == "__main__":
    slug, html = generate_seo_article()
    if slug and html:
        # Save page
        with open(slug, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"[+] Saved landing page: {slug}")
        
        # Update Sitemap
        sitemap_path = "sitemap.xml"
        new_page_url = f"{SITE_URL}/{slug}"
        
        if os.path.exists(sitemap_path):
            with open(sitemap_path, "r", encoding="utf-8") as f:
                sitemap_content = f.read()
            if slug not in sitemap_content:
                entry = f"  <url>\n    <loc>{new_page_url}</loc>\n    <changefreq>weekly</changefreq>\n    <priority>0.8</priority>\n  </url>\n</urlset>"
                sitemap_content = sitemap_content.replace("</urlset>", entry)
                with open(sitemap_path, "w", encoding="utf-8") as f:
                    f.write(sitemap_content)
                print("[+] Updated sitemap.xml")

        # Ping search engines
        ping_search_engines(new_page_url)
        notify_discord(slug.replace("-", " ").replace(".html", ""), new_page_url)
