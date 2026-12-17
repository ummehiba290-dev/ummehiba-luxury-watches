#!/usr/bin/env python3
"""
UMMEHIBA LUXURY WATCHES - TRAFFIC, SEO & VERIFIED DISCORD ENGINE (V8.0)
"""
import os
import sys
import json
import logging
import time
import html
import argparse
import urllib.request
import urllib.error
import urllib.parse
from datetime import datetime, timezone

BASE_URL = os.environ.get("BASE_URL", "https://ummehiba-watches-pk.vercel.app").rstrip("/")
WHATSAPP_PHONE_NUMBER = os.environ.get("WHATSAPP_PHONE_NUMBER", "").strip()
logger = logging.getLogger(__name__)
GSC_CODE = os.environ.get("GSC_VERIFICATION_CODE", "").strip()
INDEXNOW_KEY = os.environ.get("INDEXNOW_KEY", "").strip()
INDEXNOW_KEY_LOCATION = BASE_URL + "/" + INDEXNOW_KEY + ".txt"
INDEXNOW_ENDPOINT = "https://api.indexnow.org/indexnow"

# Auto-detect all possible Discord secret variations
DISCORD_WEBHOOK = (
    os.environ.get("DISCORD_BOSS_WEBHOOK", "").strip() or 
    os.environ.get("DEAL_LOCK_WEBHOOK", "").strip() or 
    os.environ.get("DEALS_LOCK_WEBHOOK", "").strip() or 
    os.environ.get("DISCORD_WEBHOOK", "").strip()
)

CATALOG_FILE = "catalog.json"
MEMORY_FILE = "traffic_memory.json"

ALLOWED_IMAGE_PREFIXES = ("https://", "data:image/svg+xml,", "data:image/svg+xml;", "data:image/png;base64,")


def is_valid_image_url(url: str) -> bool:
    if not url or not isinstance(url, str):
        return False
    return url.startswith(ALLOWED_IMAGE_PREFIXES)

def send_discord_alert(title, message, color=0x25d366):
    if not DISCORD_WEBHOOK or not DISCORD_WEBHOOK.startswith("http"):
        print(f"[!] WARNING: Discord webhook not configured in repository secrets! Value is empty.")
        return
    try:
        payload = {
            "content": "🛒 **UMMEHIBA LUXURY WATCHES STORE UPDATE**",
            "embeds": [{
                "title": title,
                "description": message,
                "color": color,
                "fields": [
                    {"name": "Live Store URL", "value": BASE_URL, "inline": True},
                    {"name": "Order Channel", "value": ("WhatsApp " + (WHATSAPP_PHONE_NUMBER[:4] + "****" + WHATSAPP_PHONE_NUMBER[-3:] if WHATSAPP_PHONE_NUMBER.isdigit() else "not configured")), "inline": True}
                ],
                "footer": {"text": "Ummehiba Store Autonomous Engine • Telemetry v8.0"},
                "timestamp": datetime.now(timezone.utc).isoformat()
            }]
        }
        data = json.dumps(payload).encode('utf-8')
        req = urllib.request.Request(
            DISCORD_WEBHOOK, 
            data=data, 
            headers={"Content-Type": "application/json", "User-Agent": "Ummehiba-Store/8.0"}
        )
        with urllib.request.urlopen(req, timeout=12) as resp:
            print(f"[+] DISCORD ALERT SENT SUCCESSFULLY! (HTTP {resp.status})")
    except Exception as e:
        print(f"[!] Discord notification failed ({type(e).__name__}).")

INDEX_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>__STORE_TITLE__</title>
    <meta name="description" content="__STORE_DESC__">
    <meta name="google-site-verification" content="__GSC_META__">
    <link rel="canonical" href="__CANONICAL_URL__">
    <style>
        :root { --bg-dark: #0a0a0c; --card-bg: #141418; --gold: #d4af37; --gold-light: #f3e5ab; --text-main: #f0f0f5; --text-muted: #9e9ea8; --border: #23232c; --green: #25d366; }
        * { box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; }
        body { background-color: var(--bg-dark); color: var(--text-main); line-height: 1.6; }
        .container { max-width: 1200px; margin: 0 auto; padding: 0 20px; }
        header { background: rgba(10, 10, 12, 0.95); border-bottom: 1px solid var(--border); position: sticky; top: 0; z-index: 100; backdrop-filter: blur(8px); }
        .nav-inner { display: flex; justify-content: space-between; align-items: center; padding: 18px 0; }
        .brand { font-size: 1.3rem; font-weight: 700; color: var(--gold); text-decoration: none; }
        .trust-badge { background: #1c1c24; border: 1px solid var(--border); padding: 6px 14px; border-radius: 20px; font-size: 0.85rem; color: var(--gold-light); }
        .hero { padding: 50px 0 35px; text-align: center; }
        .hero h1 { font-size: 2.3rem; color: #fff; margin-bottom: 12px; }
        .hero h1 span { color: var(--gold); }
        .hero p { color: var(--text-muted); font-size: 1.05rem; max-width: 680px; margin: 0 auto 25px; }
        .grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 25px; margin-bottom: 70px; }
        .card { background: var(--card-bg); border: 1px solid var(--border); border-radius: 10px; overflow: hidden; display: flex; flex-direction: column; }
        .card-img { width: 100%; height: 260px; object-fit: cover; }
        .card-body { padding: 20px; flex-grow: 1; display: flex; flex-direction: column; justify-content: space-between; }
        .category { font-size: 0.75rem; color: var(--gold); text-transform: uppercase; font-weight: 600; }
        .card-title { font-size: 1.15rem; margin: 8px 0 12px; color: #fff; }
        .price-box { display: flex; align-items: baseline; gap: 10px; margin-bottom: 16px; }
        .price { font-size: 1.4rem; font-weight: 700; color: #fff; }
        .old-price { font-size: 0.95rem; color: var(--text-muted); text-decoration: line-through; }
        .save-tag { background: #221c15; color: var(--gold); padding: 2px 6px; border-radius: 4px; font-size: 0.75rem; font-weight: 600; }
        .btn-group { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-top: auto; }
        .btn { display: inline-flex; align-items: center; justify-content: center; padding: 10px 14px; border-radius: 6px; font-size: 0.85rem; font-weight: 600; text-decoration: none; text-align: center; }
        .btn-details { background: #23232c; color: #fff; border: 1px solid #32323f; }
        .btn-order { background: var(--green); color: #fff; }
        footer { border-top: 1px solid var(--border); padding: 40px 0 25px; background: #070709; color: var(--text-muted); font-size: 0.85rem; text-align: center; }
    </style>
</head>
<body>
    <header>
        <div class="container nav-inner">
            <a href="/" class="brand">UMMEHIBA LUXURY WATCHES</a>
            __WHATSAPP_STATUS__
        </div>
    </header>
    <div class="container">
        <section class="hero">
            <h1>Curated Wristwatches in <span>Pakistan</span></h1>
            <p>Browse our selected watch styles. __WHATSAPP_GUIDANCE__</p>
        </section>
        <main class="grid">__PRODUCT_CARDS__</main>
    </div>
    <footer>
        <div class="container">&copy; __YEAR__ Ummehiba Luxury Watches Pakistan.</div>
    </footer>
</body>
</html>
"""

PRODUCT_PAGE_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>__PRODUCT_NAME__ - Buy in Pakistan | Ummehiba Watches</title>
    <meta name="description" content="__PRODUCT_META_DESC__">
    <meta name="google-site-verification" content="__GSC_META__">
    <link rel="canonical" href="__PRODUCT_CANONICAL__">
    <script type="application/ld+json">__PRODUCT_JSONLD__</script>
    <style>
        :root { --bg-dark: #0a0a0c; --card-bg: #141418; --gold: #d4af37; --gold-light: #f3e5ab; --text-main: #f0f0f5; --text-muted: #9e9ea8; --border: #23232c; --green: #25d366; }
        * { box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; }
        body { background-color: var(--bg-dark); color: var(--text-main); line-height: 1.6; }
        .container { max-width: 1050px; margin: 0 auto; padding: 0 20px; }
        header { background: rgba(10, 10, 12, 0.95); border-bottom: 1px solid var(--border); padding: 16px 0; position: sticky; top: 0; z-index: 100; }
        .nav-inner { display: flex; justify-content: space-between; align-items: center; }
        .brand { font-size: 1.15rem; font-weight: 700; color: var(--gold); text-decoration: none; }
        .back-link { color: var(--text-muted); text-decoration: none; font-size: 0.85rem; }
        .product-layout { display: grid; grid-template-columns: 1fr 1fr; gap: 35px; margin: 35px 0 70px; }
        @media (max-width: 768px) { .product-layout { grid-template-columns: 1fr; } }
        .gallery-box { background: var(--card-bg); border: 1px solid var(--border); border-radius: 10px; overflow: hidden; }
        .gallery-box img { width: 100%; height: auto; display: block; object-fit: cover; }
        .details-box { display: flex; flex-direction: column; }
        .sku-tag { font-size: 0.75rem; color: var(--gold); text-transform: uppercase; font-weight: 600; margin-bottom: 6px; }
        h1 { font-size: 1.75rem; color: #fff; margin-bottom: 14px; line-height: 1.3; }
        .price-section { background: #1c1c24; border: 1px solid var(--border); padding: 16px; border-radius: 8px; margin-bottom: 20px; }
        .price-row { display: flex; align-items: baseline; gap: 12px; }
        .price-val { font-size: 1.8rem; font-weight: 800; color: #fff; }
        .old-val { font-size: 1.1rem; color: var(--text-muted); text-decoration: line-through; }
        .discount-badge { background: #221c15; color: var(--gold); padding: 3px 8px; border-radius: 4px; font-weight: 700; font-size: 0.8rem; }
        .stock-status { color: #25d366; font-size: 0.85rem; font-weight: 600; margin-top: 6px; }
        .features-list { list-style: none; margin-bottom: 25px; }
        .features-list li { position: relative; padding-left: 24px; margin-bottom: 8px; color: #d1d1dc; font-size: 0.9rem; }
        .features-list li::before { content: "•"; position: absolute; left: 8px; color: var(--gold); font-weight: bold; }
        .whatsapp-cta { display: block; width: 100%; background: var(--green); color: #fff; text-align: center; padding: 14px 20px; border-radius: 6px; font-size: 1.05rem; font-weight: 700; text-decoration: none; margin-bottom: 12px; }
        .whatsapp-cta:hover { background: #1ebc59; }
        footer { border-top: 1px solid var(--border); padding: 25px 0; background: #070709; text-align: center; color: var(--text-muted); font-size: 0.8rem; }
    </style>
</head>
<body>
    <header>
        <div class="container nav-inner">
            <a href="/" class="brand">UMMEHIBA LUXURY WATCHES</a>
            <a href="/" class="back-link">&larr; Back to Catalog</a>
        </div>
    </header>
    <div class="container">
        <main class="product-layout">
            <div class="gallery-box"><img src="__PRODUCT_IMAGE__" alt="__PRODUCT_NAME__" width="600" height="600"></div>
            <div class="details-box">
                <div class="sku-tag">SKU: __PRODUCT_SKU__ | Category: __PRODUCT_CAT__</div>
                <h1>__PRODUCT_NAME__</h1>
                <div class="price-section">
                    <div class="price-row">
                        <span class="price-val">Rs. __PRICE_FMT__</span>
                        <span class="old-val">Rs. __OLD_PRICE_FMT__</span>
                        <span class="discount-badge">Save Rs. __SAVE_FMT__</span>
                    </div>
                    <div class="stock-status">__STOCK_STATUS__</div>
                </div>
                <ul class="features-list">__FEATURES_HTML__</ul>
                __WHATSAPP_CTA__
            </div>
        </main>
    </div>
    <footer>
        <div class="container">&copy; __YEAR__ Ummehiba Luxury Watches Pakistan.</div>
    </footer>
</body>
</html>
"""

def load_catalog():
    if not os.path.exists(CATALOG_FILE):
        print("[FATAL] catalog.json not found!")
        sys.exit(1)
    with open(CATALOG_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, list) or not data:
        raise ValueError("catalog.json must contain a non-empty product list")
    seen_skus, seen_slugs = set(), set()
    private_fields = {"wholesale_cost", "cost", "unit_cost", "profit", "profit_margin", "margin", "supplier_price"}
    for i, product in enumerate(data):
        if not isinstance(product, dict):
            raise ValueError(f"Product at index {i} must be an object")
        leaked = private_fields.intersection(k.lower() for k in product)
        if leaked:
            raise ValueError(f"Private business fields are not allowed in public catalog: {', '.join(sorted(leaked))}")
        for key in ("sku", "name", "slug", "category", "description", "image_url"):
            if not isinstance(product.get(key), str) or not product[key].strip():
                raise ValueError(f"Product at index {i} has missing/invalid {key}")
        for key in ("price", "original_price", "stock"):
            if not isinstance(product.get(key), int) or isinstance(product.get(key), bool) or product[key] < 0:
                raise ValueError(f"Product {product['sku']} has invalid {key}")
        if product["price"] <= 0 or product["original_price"] < product["price"]:
            raise ValueError(f"Product {product['sku']} has invalid pricing")
        if product["sku"] in seen_skus or product["slug"] in seen_slugs:
            raise ValueError("Duplicate SKU or product slug in catalog")
        seen_skus.add(product["sku"]); seen_slugs.add(product["slug"])
        if not is_valid_image_url(product["image_url"]):
            raise ValueError(f"Product {product['sku']} image URL has an unsupported scheme or MIME type")
        if not isinstance(product.get("features"), list) or not all(isinstance(x, str) for x in product["features"]):
            raise ValueError(f"Product {product['sku']} features must be a list of strings")
    return data

def generate_wa_link(name, price, sku):
    if not WHATSAPP_PHONE_NUMBER.isdigit():
        return ""
    msg = "Assalam o Alaikum! Mujhe ye watch order enquiry bhejni hai:\\n\\n*Product:* " + name + "\\n*SKU:* " + sku + "\\n*Price:* Rs. " + f"{price:,}" + "\\n\\nDelivery Details:\\nName:\\nPhone:\\nComplete Address:\\nCity:"
    return "https://wa.me/" + WHATSAPP_PHONE_NUMBER + "?text=" + urllib.parse.quote(msg)
def prune_obsolete_product_pages(catalog):
    """Remove stale generated product pages that are no longer in catalog.json."""
    active = {product["slug"] + ".html" for product in catalog}
    removed = []
    for filename in os.listdir("."):
        if filename.startswith("product-w-") and filename.endswith(".html") and filename not in active:
            os.remove(filename)
            removed.append(filename)
    if removed:
        print("[+] Removed obsolete product pages: " + ", ".join(sorted(removed)))


def run_build_phase():
    print("[*] Running Build Phase (Generating 100% Dedicated Watch Store)...")
    catalog = load_catalog()
    prune_obsolete_product_pages(catalog)
    current_year = str(datetime.now(timezone.utc).year)

    if INDEXNOW_KEY:
        with open(INDEXNOW_KEY + ".txt", "w", encoding="utf-8") as f:
            f.write(INDEXNOW_KEY)

    with open("robots.txt", "w", encoding="utf-8") as f:
        f.write("User-agent: *\nAllow: /\n\nSitemap: " + BASE_URL + "/sitemap.xml\n")

    cards_html = []
    sitemap_urls = [BASE_URL + "/"]

    for p in catalog:
        slug = p["slug"]
        filename = slug + ".html"
        canonical = BASE_URL + "/" + filename
        sitemap_urls.append(canonical)

        wa_url = generate_wa_link(p["name"], p["price"], p["sku"])
        wa_cta = ('<a href="' + html.escape(wa_url, quote=True) + '" class="whatsapp-cta" target="_blank" rel="noopener">Order on WhatsApp (confirm availability)</a>') if wa_url else ""
        feat_html = "".join(["<li>" + html.escape(item) + "</li>" for item in p["features"]])
        save_val = p["original_price"] - p["price"]

        p_page = PRODUCT_PAGE_TEMPLATE
        p_page = p_page.replace("__PRODUCT_NAME__", html.escape(p["name"]))
        p_page = p_page.replace("__PRODUCT_META_DESC__", html.escape(p["description"]))
        p_page = p_page.replace("__GSC_META__", html.escape(GSC_CODE))
        p_page = p_page.replace("__PRODUCT_CANONICAL__", html.escape(canonical, quote=True))
        product_schema = {
            "@context": "https://schema.org", "@type": "Product",
            "name": p["name"], "description": p["description"], "sku": p["sku"],
            "image": [p["image_url"]],
            "offers": {"@type": "Offer", "url": canonical, "priceCurrency": "PKR",
                       "price": str(p["price"]),
                       "availability": "https://schema.org/InStock" if p["stock"] > 0 else "https://schema.org/OutOfStock"}
        }
        p_page = p_page.replace("__PRODUCT_JSONLD__", json.dumps(product_schema, ensure_ascii=False).replace("<", "\\u003c"))
        p_page = p_page.replace("__STOCK_STATUS__", "In stock" if p["stock"] > 0 else "Availability must be confirmed on WhatsApp")
        p_page = p_page.replace("__PRODUCT_IMAGE__", html.escape(p["image_url"], quote=True))
        p_page = p_page.replace("__PRODUCT_SKU__", html.escape(p["sku"]))
        p_page = p_page.replace("__PRODUCT_CAT__", html.escape(p["category"]))
        p_page = p_page.replace("__PRICE_FMT__", f"{p['price']:,}")
        p_page = p_page.replace("__OLD_PRICE_FMT__", f"{p['original_price']:,}")
        p_page = p_page.replace("__SAVE_FMT__", f"{save_val:,}")
        p_page = p_page.replace("__FEATURES_HTML__", feat_html)
        p_page = p_page.replace("__WHATSAPP_CTA__", wa_cta)
        p_page = p_page.replace("__YEAR__", current_year)

        with open(filename, "w", encoding="utf-8") as f:
            f.write(p_page)

        card_str = '<div class="card">'
        card_str += '<img src="' + html.escape(p["image_url"]) + '" alt="' + html.escape(p["name"]) + '" class="card-img" loading="lazy">'
        card_str += '<div class="card-body"><div>'
        card_str += '<span class="category">' + html.escape(p["category"]) + '</span>'
        card_str += '<h2 class="card-title">' + html.escape(p["name"]) + '</h2>'
        card_str += '<div class="price-box"><span class="price">Rs. ' + f"{p['price']:,}" + '</span>'
        card_str += '<span class="old-price">Rs. ' + f"{p['original_price']:,}" + '</span>'
        card_str += '<span class="save-tag">Save Rs. ' + f"{save_val:,}" + '</span></div></div>'
        card_str += '<div class="btn-group">'
        card_str += '<a href="/' + filename + '" class="btn btn-details">View Details</a>'
        if wa_url:
            card_str += '<a href="' + html.escape(wa_url, quote=True) + '" class="btn btn-order" target="_blank" rel="noopener">Order Now</a>'
        card_str += '</div></div></div>'
        cards_html.append(card_str)

    idx_page = INDEX_TEMPLATE
    idx_page = idx_page.replace("__STORE_TITLE__", "Ummehiba Luxury Watches Pakistan | Official Store")
    idx_page = idx_page.replace("__STORE_DESC__", "Curated automatic, chronograph and quartz luxury watches in Pakistan.")
    idx_page = idx_page.replace("__GSC_META__", html.escape(GSC_CODE))
    idx_page = idx_page.replace("__CANONICAL_URL__", BASE_URL + "/")
    idx_page = idx_page.replace("__PRODUCT_CARDS__", "\n".join(cards_html))
    idx_page = idx_page.replace("__WHATSAPP_STATUS__", '<div class="trust-badge">WhatsApp enquiries available</div>' if WHATSAPP_PHONE_NUMBER.isdigit() else "")
    idx_page = idx_page.replace("__WHATSAPP_GUIDANCE__", "Confirm availability and delivery details with us on WhatsApp." if WHATSAPP_PHONE_NUMBER.isdigit() else "Contact options will be shown when available.")
    idx_page = idx_page.replace("__YEAR__", current_year)

    if not os.path.exists("index.html"):
        with open("index.html", "w", encoding="utf-8") as f:
            f.write(idx_page)

    today_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    sitemap_lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in sitemap_urls:
        sitemap_lines.append("  <url><loc>" + u + "</loc><lastmod>" + today_str + "</lastmod><changefreq>daily</changefreq></url>")
    sitemap_lines.append("</urlset>")

    with open("sitemap.xml", "w", encoding="utf-8") as f:
        f.write("\n".join(sitemap_lines))

    print("[+] Store generation complete. Product image URLs were validated for HTTPS; image content was not independently verified.")

def run_verify_phase():
    print("[*] Running Verification & Discord Telemetry Phase...")
    masked = WHATSAPP_PHONE_NUMBER[:4] + "****" + WHATSAPP_PHONE_NUMBER[-3:] if WHATSAPP_PHONE_NUMBER.isdigit() else "not configured"
    logger.info("WhatsApp configuration status: %s", masked)
    catalog = load_catalog()
    urls = [BASE_URL + "/"] + [BASE_URL + "/" + p["slug"] + ".html" for p in catalog]

    live_count = 0
    failed_urls = []
    for u in urls:
        try:
            req = urllib.request.Request(u, headers={"User-Agent": "Ummehiba-Verifier/8.0"})
            with urllib.request.urlopen(req, timeout=15) as res:
                if res.status == 200:
                    live_count += 1
                    print("  [200 OK] " + u)
                else:
                    failed_urls.append((u, f"HTTP {res.status}"))
                    print(f"  [FAIL] {u} -> HTTP {res.status}")
        except Exception as e:
            failed_urls.append((u, f"{type(e).__name__}: {e}"))
            print("  [FAIL] " + u + " -> " + str(e))

    all_live = not failed_urls
    status_text = "ALL PAGES LIVE" if all_live else f"ACTION REQUIRED: {len(failed_urls)} URL(S) FAILED"
    details = "\n".join(f"• {u} — {reason}" for u, reason in failed_urls[:10])
    summary = (
        f"**{status_text}**\n\n"
        f"• **Status:** {live_count}/{len(urls)} pages returned HTTP 200\n"
        f"• **Catalog:** {len(catalog)} products checked\n"
        f"• **Store:** {BASE_URL}\n"
        f"• **Order route:** WhatsApp {masked}"
        + (f"\n\n**Failed URLs:**\n{details}" if details else "")
    )
    send_discord_alert(
        "Ummehiba Store Verification",
        summary,
        0x25d366 if all_live else 0xe74c3c
    )
    if not all_live:
        raise SystemExit(f"Verification failed: {len(failed_urls)} of {len(urls)} URLs did not return HTTP 200.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["all", "build", "verify"], default="all")
    args = parser.parse_args()

    if args.mode == "build":
        run_build_phase()
    elif args.mode == "verify":
        run_verify_phase()
    else:
        run_build_phase()
        time.sleep(2)
        run_verify_phase()
