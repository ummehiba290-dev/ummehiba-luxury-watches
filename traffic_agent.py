import os
import requests
import json
import random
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
    Target Audience: Pakistani buyers in {city} looking for Cash on Delivery luxury watches.
    Target Keyword: '{target_kw}'
    
    Must Include:
    - <h1> with target keyword.
    - Mention Free Delivery & Cash on Delivery (COD) all over {city} and Pakistan.
    - Mention 7-day warranty and 'Open Parcel Before Payment' policy.
    - A clear Call to Action (CTA) button linking back to '{SITE_URL}' with text 'Browse Full Catalog & Order on WhatsApp'.
    - Clean inline CSS styling (dark luxury theme: black #07090e background, gold #e5b95f accents).
    
    Return ONLY valid HTML inside <body> tag without markdown code blocks.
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
        html_body = html_body.replace("```html", "").replace("```", "").strip()
        
        slug = target_kw.lower().replace(" ", "-") + ".html"
        full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{target_kw.title()} | Ummehiba Luxury Watches</title>
    <meta name="description" content="Shop {target_kw} with Free Cash on Delivery across {city} & Pakistan. Open parcel before payment.">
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
        print(f"[!] Error generating SEO page: {e}")
        return None, None

def ping_search_engines(new_url):
    """Pings Google and Bing IndexNow to immediately crawl the new page"""
    print(f"[*] Pinging search engines for: {new_url}")
    
    # 1. Google Sitemap Ping
    try:
        requests.get(f"https://www.google.com/ping?sitemap={SITE_URL}/sitemap.xml", timeout=10)
        print("[+] Google pinged successfully.")
    except Exception as e:
        print(f"[!] Google ping failed: {e}")

    # 2. Bing & Yandex IndexNow Protocol
    try:
        indexnow_payload = {
            "host": "ummehiba-watches-pk.vercel.app",
            "key": "ummehibawatches2025",
            "urlList": [new_url, SITE_URL]
        }
        res = requests.post("https://api.indexnow.org/indexnow", json=indexnow_payload, timeout=10)
        print(f"[+] IndexNow Response: {res.status_code}")
    except Exception as e:
        print(f"[!] IndexNow ping failed: {e}")

def notify_discord(target_kw, page_url):
    """Alerts your Discord when a new traffic magnet page is indexed"""
    if not DISCORD_WEBHOOK:
        return
    payload = {
        "content": f"🚀 **REAL TRAFFIC AGENT DEPLOYED NEW PAGE**\n"
                   f"🎯 **Target Keyword:** `{target_kw}`\n"
                   f"🌐 **Indexed URL:** {page_url}\n"
                   f"⚡ *Google & Bing have been pinged to rank this page for Pakistani buyers!*"
    }
    requests.post(DISCORD_WEBHOOK, json=payload)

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
