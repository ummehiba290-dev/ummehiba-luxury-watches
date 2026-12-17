"""Optional SEO content helper. Drafts must be reviewed before publication."""
import html
import os
import random
import requests
from urllib.parse import urlparse

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
SITE_URL = os.getenv("BASE_URL", "https://ummehiba-watches-pk.vercel.app").rstrip("/")
WHATSAPP_PHONE_NUMBER = os.getenv("WHATSAPP_PHONE_NUMBER", "").strip()
CITIES = ["Karachi", "Lahore", "Islamabad", "Rawalpindi", "Faisalabad", "Multan", "Peshawar"]
TOPICS = [
    "how to choose a watch for everyday style",
    "watch gift ideas for couples",
    "how to compare watch designs and prices",
    "simple guide to choosing a strap watch"
]

def generate_seo_draft():
    if not GEMINI_API_KEY:
        print("[INFO] GEMINI_API_KEY not configured; no AI draft generated.")
        return None, None
    city = random.choice(CITIES)
    topic = random.choice(TOPICS)
    keyword = f"{topic} in {city}"
    prompt = f"""
Write a useful, original buying guide in HTML for Pakistani readers.
Topic: {keyword}
Use only general advice. Do not invent product specifications, warranty,
stock, delivery speed, free delivery, COD, open-parcel policy, or customer reviews.
Do not claim a page is indexed or ranked. Include a clear note that buyers
should confirm current price, availability and delivery details on WhatsApp.
Return only semantic HTML fragments, no markdown fences.
"""
    endpoint = (
        "https://generativelanguage.googleapis.com/v1beta/models/"
        "gemini-1.5-flash:generateContent"
    )
    try:
        response = requests.post(
            endpoint,
            params={"key": GEMINI_API_KEY},
            json={"contents": [{"parts": [{"text": prompt}]}]},
            timeout=30,
        )
        response.raise_for_status()
        data = response.json()
        html_body = data["candidates"][0]["content"]["parts"][0]["text"]
        html_body = html_body.replace("```html", "").replace("```", "").strip()
        slug = keyword.lower().replace(" ", "-")
        return slug, html_body
    except (requests.RequestException, KeyError, IndexError, TypeError, ValueError) as exc:
        print(f"[WARN] SEO draft generation failed: {type(exc).__name__}.")
        return None, None

def submit_to_indexnow(urls):
    """Submit eligible site URLs to IndexNow; skip safely when no key is configured."""
    indexnow_key = os.getenv("INDEXNOW_KEY", "").strip()
    if not indexnow_key:
        print("IndexNow key missing. Skipping submission.")
        return False

    parsed_site = urlparse(SITE_URL)
    if parsed_site.scheme != "https" or not parsed_site.netloc:
        print("IndexNow site URL is invalid. Skipping submission.")
        return False

    valid_urls = []
    for url in urls or []:
        parsed_url = urlparse(str(url))
        if parsed_url.scheme == "https" and parsed_url.netloc.lower() == parsed_site.netloc.lower():
            valid_urls.append(parsed_url.geturl())

    if not valid_urls:
        print("No eligible same-host HTTPS URLs for IndexNow.")
        return False

    try:
        response = requests.post(
            "https://api.indexnow.org/indexnow",
            json={"host": parsed_site.netloc, "key": indexnow_key, "urlList": valid_urls},
            headers={"Content-Type": "application/json; charset=utf-8"},
            timeout=20,
        )
        response.raise_for_status()
        print(f"IndexNow submission accepted for {len(valid_urls)} URL(s).")
        return True
    except requests.RequestException as exc:
        print(f"[WARN] IndexNow submission failed: {type(exc).__name__}.")
        return False

def main():
    slug, body = generate_seo_draft()
    if not slug or not body:
        return
    print(f"[DRAFT ONLY] {slug}.html")
    print("Review factual claims, HTML and duplicate content before publishing.")
    wa_section = ('<a href="https://wa.me/' + html.escape(WHATSAPP_PHONE_NUMBER, quote=True) + '">Order on WhatsApp</a>') if WHATSAPP_PHONE_NUMBER.isdigit() else ""
    with open("seo-draft.html", "w", encoding="utf-8") as f:
        f.write(
            "<!doctype html><html lang='en'><head><meta charset='utf-8'>"
            "<meta name='viewport' content='width=device-width,initial-scale=1'>"
            f"<title>{html.escape(slug.replace('-', ' ').title(), quote=True)} | Ummehiba</title>"
            f"<link rel='canonical' href='{html.escape(SITE_URL, quote=True)}/'></head><body>{html.escape(body)}"
            f"<p>Confirm current price, availability and delivery details via {wa_section}.</p></body></html>"
        )
    print("[OK] Saved seo-draft.html; it was not added to the sitemap or published.")

if __name__ == "__main__":
    main()
