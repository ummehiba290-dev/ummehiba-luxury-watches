#!/usr/bin/env python3
"""
UMMEHIBA LUXURY WATCHES - TRAFFIC, SEO & VERIFICATION ENGINE (V6.0)
"""
import os
import sys
import json
import time
import html
import re
import argparse
import urllib.request
import urllib.error
import urllib.parse
from datetime import datetime, timezone

BASE_URL = os.environ.get("BASE_URL", "https://ummehiba-watches-pk.vercel.app").rstrip("/")
WHATSAPP_NUMBER = os.environ.get("WHATSAPP_NUMBER", "923308466519").strip()
GSC_CODE = os.environ.get("GSC_VERIFICATION_CODE", "RmwSZrV1rgQ54LgvkHaDMoHDAFhiRV8OGr71sWPkEYo").strip()
GA4_ID = os.environ.get("GA4_MEASUREMENT_ID", "G-W123456789").strip()
INDEXNOW_KEY = os.environ.get("INDEXNOW_KEY", "ummehiba8f3a9c2e2025verified").strip()
INDEXNOW_KEY_LOCATION = f"{BASE_URL}/{INDEXNOW_KEY}.txt"
INDEXNOW_ENDPOINT = "https://api.indexnow.org/indexnow"

DISCORD_WEBHOOK = os.environ.get("DISCORD_WEBHOOK", "").strip() or os.environ.get("DEALS_LOCK_WEBHOOK", "").strip()
CATALOG_FILE = "catalog.json"
MEMORY_FILE = "traffic_memory.json"

INDEX_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>__STORE_TITLE__</title>
    <meta name="description" content="__STORE_DESC__">
    <meta name="google-site-verification" content="__GSC_META__">
    <link rel="canonical" href="__CANONICAL_URL__">
    <meta property="og:title" content="__STORE_TITLE__">
    <meta property="og:description" content="__STORE_DESC__">
    <meta property="og:url" content="__CANONICAL_URL__">
    <meta property="og:type" content="website">
    <meta property="og:image" content="__HERO_IMAGE__">
    <script async src="https://www.googletagmanager.com/gtag/js?id=__GA4_ID__"></script>
    <script>
      window.dataLayer = window.dataLayer || [];
      function gtag(){dataLayer.push(arguments);}
      gtag('js', new Date());
      gtag('config', '__GA4_ID__');
    </script>
    <script type="application/ld+json">__ORG_SCHEMA_JSON__</script>
    <style>
        :root { --bg-dark: #0a0a0c; --card-bg: #141418; --gold: #d4af37; --gold-light: #f3e5ab; --text-main: #f0f0f5; --text-muted: #9e9ea8; --border: #23232c; --green: #25d366; --disabled: #4a4a5a; }
        * { box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; }
        body { background-color: var(--bg-dark); color: var(--text-main); line-height: 1.6; }
        .container { max-width: 1200px; margin: 0 auto; padding: 0 20px; }
        header { background: rgba(10, 10, 12, 0.95); border-bottom: 1px solid var(--border); position: sticky; top: 0; z-index: 100; backdrop-filter: blur(8px); }
        .nav-inner { display: flex; justify-content: space-between; align-items: center; padding: 18px 0; }
        .brand { font-size: 1.3rem; font-weight: 700; color: var(--gold); text-decoration: none; letter-spacing: 0.5px; }
        .trust-badge { background: #1c1c24; border: 1px solid var(--border); padding: 6px 14px; border-radius: 20px; font-size: 0.85rem; color: var(--gold-light); }
        .hero { padding: 50px 0 35px; text-align: center; }
        .hero h1 { font-size: 2.3rem; color: #fff; margin-bottom: 12px; }
        .hero h1 span { color: var(--gold); }
        .hero p { color: var(--text-muted); font-size: 1.05rem; max-width: 680px; margin: 0 auto 25px; }
        .usp-bar { display: flex; justify-content: center; gap: 15px; flex-wrap: wrap; margin-bottom: 40px; }
        .usp-item { background: var(--card-bg); border: 1px solid var(--border); padding: 8px 16px; border-radius: 6px; font-size: 0.85rem; }
        .grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 25px; margin-bottom: 70px; }
        .card { background: var(--card-bg); border: 1px solid var(--border); border-radius: 10px; overflow: hidden; display: flex; flex-direction: column; transition: transform 0.2s, border-color 0.2s; }
        .card:hover { transform: translateY(-4px); border-color: var(--gold); }
        .card-img { width: 100%; height: 250px; object-fit: cover; }
        .card-body { padding: 20px; flex-grow: 1; display: flex; flex-direction: column; justify-content: space-between; }
        .category { font-size: 0.75rem; color: var(--gold); text-transform: uppercase; font-weight: 600; letter-spacing: 0.5px; }
        .card-title { font-size: 1.15rem; margin: 8px 0 12px; color: #fff; line-height: 1.4; }
        .price-box { display: flex; align-items: baseline; gap: 10px; margin-bottom: 16px; }
        .price { font-size: 1.4rem; font-weight: 700; color: #fff; }
        .old-price { font-size: 0.95rem; color: var(--text-muted); text-decoration: line-through; }
        .save-tag { background: #221c15; color: var(--gold); padding: 2px 6px; border-radius: 4px; font-size: 0.75rem; font-weight: 600; }
        .btn-group { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-top: auto; }
        .btn { display: inline-flex; align-items: center; justify-content: center; padding: 10px 14px; border-radius: 6px; font-size: 0.85rem; font-weight: 600; text-decoration: none; text-align: center; }
        .btn-details { background: #23232c; color: #fff; border: 1px solid #32323f; }
        .btn-details:hover { background: #2d2d38; }
        .btn-order { background: var(--green); color: #fff; }
        .btn-order:hover { background: #1ebc59; }
        .btn-disabled { background: var(--disabled); color: #888; cursor: not-allowed; }
        footer { border-top: 1px solid var(--border); padding: 40px 0 25px; background: #070709; color: var(--text-muted); font-size: 0.85rem; }
        .footer-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 25px; margin-bottom: 30px; }
        .footer-brand { color: var(--gold); font-size: 1.1rem; font-weight: 700; margin-bottom: 8px; }
        .copyright { text-align: center; border-top: 1px solid var(--border); padding-top: 20px; font-size: 0.8rem; }
    </style>
</head>
<body>
    <header>
        <div class="container nav-inner">
            <a href="/" class="brand">UMMEHIBA LUXURY WATCHES</a>
            <div class="trust-badge">Cash on Delivery Across Pakistan</div>
        </div>
    </header>
    <div class="container">
        <section class="hero">
            <h1>Curated Wristwatches in <span>Pakistan</span></h1>
            <p>Direct courier delivery to your doorstep. Browse our collection of automatic skeleton, quartz chronograph, and minimalist timepieces.</p>
            <div class="usp-bar">
                <div class="usp-item">Cash on Delivery Nationwide</div>
                <div class="usp-item">Courier Tracking Provided</div>
                <div class="usp-item">Secure Standard Packaging</div>
            </div>
        </section>
        <main class="grid">__PRODUCT_CARDS__</main>
    </div>
    <footer>
        <div class="container">
            <div class="footer-grid">
                <div>
                    <div class="footer-brand">UMMEHIBA WATCHES PK</div>
                    <p>Domestic distribution of curated wristwatches with reliable cash on delivery across Pakistan.</p>
                </div>
                <div>
                    <h4 style="color:#fff; margin-bottom:8px;">Customer Desk</h4>
                    <p>WhatsApp: +__WHATSAPP_NUMBER__</p>
                    <p>Support Hours: Mon - Sat, 10:00 AM - 8:00 PM</p>
                </div>
                <div>
                    <h4 style="color:#fff; margin-bottom:8px;">Delivery Network</h4>
                    <p>Karachi, Lahore, Islamabad, Rawalpindi, Faisalabad, Multan, Peshawar, and regional courier destinations.</p>
                </div>
            </div>
            <div class="copyright">&copy; __YEAR__ Ummehiba Luxury Watches Pakistan. All rights reserved.</div>
        </div>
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
    <meta property="og:title" content="__PRODUCT_NAME__">
    <meta property="og:description" content="__PRODUCT_META_DESC__">
    <meta property="og:url" content="__PRODUCT_CANONICAL__">
    <meta property="og:type" content="product">
    <meta property="og:image" content="__PRODUCT_IMAGE__">
    <script async src="https://www.googletagmanager.com/gtag/js?id=__GA4_ID__"></script>
    <script>
      window.dataLayer = window.dataLayer || [];
      function gtag(){dataLayer.push(arguments);}
      gtag('js', new Date());
      gtag('config', '__GA4_ID__');
    </script>
    <script type="application/ld+json">__PRODUCT_SCHEMA_JSON__</script>
    <style>
        :root { --bg-dark: #0a0a0c; --card-bg: #141418; --gold: #d4af37; --gold-light: #f3e5ab; --text-main: #f0f0f5; --text-muted: #9e9ea8; --border: #23232c; --green: #25d366; --disabled: #4a4a5a; }
        * { box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; }
        body { background-color: var(--bg-dark); color: var(--text-main); line-height: 1.6; }
        .container { max-width: 1050px; margin: 0 auto; padding: 0 20px; }
        header { background: rgba(10, 10, 12, 0.95); border-bottom: 1px solid var(--border); padding: 16px 0; position: sticky; top: 0; z-index: 100; }
        .nav-inner { display: flex; justify-content: space-between; align-items: center; }
        .brand { font-size: 1.15rem; font-weight: 700; color: var(--gold); text-decoration: none; }
        .back-link { color: var(--text-muted); text-decoration: none; font-size: 0.85rem; }
        .back-link:hover { color: #fff; }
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
        .stock-out { color: #ff6b6b; font-size: 0.85rem; font-weight: 600; margin-top: 6px; }
        .features-list { list-style: none; margin-bottom: 25px; }
        .features-list li { position: relative; padding-left: 24px; margin-bottom: 8px; color: #d1d1dc; font-size: 0.9rem; }
        .features-list li::before { content: "•"; position: absolute; left: 8px; color: var(--gold); font-weight: bold; }
        .whatsapp-cta { display: block; width: 100%; background: var(--green); color: #fff; text-align: center; padding: 14px 20px; border-radius: 6px; font-size: 1.05rem; font-weight: 700; text-decoration: none; margin-bottom: 12px; }
        .whatsapp-cta:hover { background: #1ebc59; }
        .whatsapp-cta-disabled { display: block; width: 100%; background: var(--disabled); color: #888; text-align: center; padding: 14px 20px; border-radius: 6px; font-size: 1.05rem; font-weight: 700; text-decoration: none; pointer-events: none; margin-bottom: 12px; }
        .security-note { text-align: center; font-size: 0.8rem; color: var(--text-muted); }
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
                    __STOCK_STATUS_HTML__
                </div>
                <ul class="features-list">__FEATURES_HTML__</ul>
                __CTA_BUTTON_HTML__
                <p class="security-note">Cash on Delivery available. Check package exterior upon courier handover.</p>
            </div>
        </main>
    </div>
    <footer>
        <div class="container">&copy; __YEAR__ Ummehiba Luxury Watches Pakistan. Support: +__WHATSAPP_NUMBER__.</div>
    </footer>
</body>
</html>
"""def load_and_validate_catalog():
    if not os.path.exists(CATALOG_FILE):
        print(f"[FATAL] {CATALOG_FILE} missing!")
        sys.exit(1)
    with open(CATALOG_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, list) or len(data) == 0:
        print("[FATAL] Catalog empty!")
        sys.exit(1)
    return data

def build_schema_org(product, canonical_url):
    schema = {
        "@context": "https://schema.org/",
        "@type": "Product",
        "name": product["name"],
        "image": [product["image_url"]],
        "description": product["description"],
        "sku": product["sku"],
        "brand": {"@type": "Brand", "name": "Ummehiba Luxury Watches"},
        "offers": {
            "@type": "Offer",
            "url": canonical_url,
            "priceCurrency": "PKR",
            "price": str(product["price"]),
            "priceValidUntil": "2026-12-31",
            "itemCondition": "https://schema.org/NewCondition",
            "availability": "https://schema.org/InStock" if product["stock"] > 0 else "https://schema.org/OutOfStock",
            "seller": {"@type": "Organization", "name": "Ummehiba Luxury Watches Pakistan"}
        }
    }
    return json.dumps(schema, indent=2)

def build_organization_schema():
    schema = {
        "@context": "https://schema.org",
        "@type": "OnlineStore",
        "name": "Ummehiba Luxury Watches Pakistan",
        "url": BASE_URL,
        "description": "Domestic distribution of verified luxury wristwatches with Cash on Delivery across Pakistan.",
        "telephone": f"+{WHATSAPP_NUMBER}",
        "priceRange": "PKR 1999 - PKR 4499"
    }
    return json.dumps(schema, indent=2)

def generate_whatsapp_link(product_name, product_price, sku, phone):
    msg = f"Assalam o Alaikum! Mujhe ye watch Cash on Delivery par order karni hai:\n\n*Product:* {product_name}\n*SKU:* {sku}\n*Price:* Rs. {product_price:,}\n\nDelivery Details:\nName:\nPhone:\nComplete Address:\nCity:"
    return f"https://wa.me/{phone}?text={urllib.parse.quote(msg)}"

def run_build_phase():
    print("\n=== [PHASE 1: BUILD ENGINE] ===")
    catalog = load_and_validate_catalog()
    current_year = str(datetime.now(timezone.utc).year)

    with open(f"{INDEXNOW_KEY}.txt", "w", encoding="utf-8") as f:
        f.write(INDEXNOW_KEY)
    with open("robots.txt", "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE_URL}/sitemap.xml\n")

    cards_html = []
    sitemap_urls = [f"{BASE_URL}/"]

    for p in catalog:
        prod_slug = p["slug"]
        prod_filename = f"{prod_slug}.html"
        prod_canonical = f"{BASE_URL}/{prod_filename}"
        sitemap_urls.append(prod_canonical)

        wa_link = generate_whatsapp_link(p["name"], p["price"], p["sku"], WHATSAPP_NUMBER)
        features_li = "".join([f"<li>{html.escape(f)}</li>" for f in p["features"]])
        is_in_stock = p["stock"] > 0

        p_html = PRODUCT_PAGE_TEMPLATE
        p_html = p_html.replace("__PRODUCT_NAME__", html.escape(p["name"]))
        p_html = p_html.replace("__PRODUCT_META_DESC__", html.escape(p["description"]))
        p_html = p_html.replace("__GSC_META__", html.escape(GSC_CODE))
        p_html = p_html.replace("__GA4_ID__", html.escape(GA4_ID))
        p_html = p_html.replace("__PRODUCT_CANONICAL__", prod_canonical)
        p_html = p_html.replace("__PRODUCT_IMAGE__", html.escape(p["image_url"]))
        p_html = p_html.replace("__PRODUCT_SCHEMA_JSON__", build_schema_org(p, prod_canonical))
        p_html = p_html.replace("__PRODUCT_SKU__", html.escape(p["sku"]))
        p_html = p_html.replace("__PRODUCT_CAT__", html.escape(p["category"]))
        p_html = p_html.replace("__PRICE_FMT__", f"{p['price']:,}")
        p_html = p_html.replace("__OLD_PRICE_FMT__", f"{p['original_price']:,}")
        p_html = p_html.replace("__SAVE_FMT__", f"{(p['original_price'] - p['price']):,}")
        p_html = p_html.replace("__STOCK_STATUS_HTML__", '<div class="stock-status">● In Stock</div>' if is_in_stock else '<div class="stock-out">○ Out of Stock</div>')
        p_html = p_html.replace("__CTA_BUTTON_HTML__", f'<a href="{wa_link}" class="whatsapp-cta" target="_blank">Order on WhatsApp</a>' if is_in_stock else '<a href="#" class="whatsapp-cta-disabled">Out of Stock</a>')
        p_html = p_html.replace("__FEATURES_HTML__", features_li)
        p_html = p_html.replace("__WHATSAPP_NUMBER__", html.escape(WHATSAPP_NUMBER))
        p_html = p_html.replace("__YEAR__", current_year)

        with open(prod_filename, "w", encoding="utf-8") as f:
            f.write(p_html)

        btn_order = f'<a href="{wa_link}" class="btn btn-order" target="_blank">Order Now</a>' if is_in_stock else '<span class="btn btn-disabled">Out of Stock</span>'
        cards_html.append(f"""
        <div class="card">
            <img src="{html.escape(p['image_url'])}" alt="{html.escape(p['name'])}" class="card-img" loading="lazy">
            <div class="card-body">
                <div>
                    <span class="category">{html.escape(p['category'])}</span>
                    <h2 class="card-title">{html.escape(p['name'])}</h2>
                    <div class="price-box">
                        <span class="price">Rs. {p['price']:,}</span>
                        <span class="old-price">Rs. {p['original_price']:,}</span>
                        <span class="save-tag">Save Rs. {(p['original_price'] - p['price']):,}</span>
                    </div>
                </div>
                <div class="btn-group">
                    <a href="/{prod_filename}" class="btn btn-details">View Details</a>
                    {btn_order}
                </div>
            </div>
        </div>
        """)

    idx_html = INDEX_TEMPLATE
    idx_html = idx_html.replace("__STORE_TITLE__", "Ummehiba Luxury Watches Pakistan | Official Store")
    idx_html = idx_html.replace("__STORE_DESC__", "Curated automatic, chronograph and quartz luxury watches in Pakistan.")
    idx_html = idx_html.replace("__GSC_META__", html.escape(GSC_CODE))
    idx_html = idx_html.replace("__GA4_ID__", html.escape(GA4_ID))
    idx_html = idx_html.replace("__CANONICAL_URL__", f"{BASE_URL}/")
    idx_html = idx_html.replace("__HERO_IMAGE__", html.escape(catalog[0]["image_url"]))
    idx_html = idx_html.replace("__ORG_SCHEMA_JSON__", build_organization_schema())
    idx_html = idx_html.replace("__PRODUCT_CARDS__", "\n".join(cards_html))
    idx_html = idx_html.replace("__WHATSAPP_NUMBER__", html.escape(WHATSAPP_NUMBER))
    idx_html = idx_html.replace("__YEAR__", current_year)

    with open("index.html", "w", encoding="utf-8") as f:
        f.write(idx_html)

    today_iso = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    sitemap_items = [f"  <url><loc>{u}</loc><lastmod>{today_iso}</lastmod><changefreq>daily</changefreq></url>" for u in sitemap_urls]
    with open("sitemap.xml", "w", encoding="utf-8") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(sitemap_items) + "\n</urlset>")

    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump({"last_build_utc": datetime.now(timezone.utc).isoformat(), "total_catalog_items": len(catalog)}, f, indent=2)
    print("[+] Build Complete!")

def run_verification_phase():
    print("\n=== [PHASE 2: LIVE VERIFICATION & INDEXNOW] ===")
    catalog = load_and_validate_catalog()
    urls_to_test = [f"{BASE_URL}/"] + [f"{BASE_URL}/{p['slug']}.html" for p in catalog]

    for url in urls_to_test:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Ummehiba-Live-Verifier/6.0"})
            with urllib.request.urlopen(req, timeout=15) as resp:
                print(f"  [200 OK] {url}")
        except Exception as e:
            print(f"  [FAIL] {url} -> {e}")

    try:
        host_name = urllib.parse.urlparse(BASE_URL).netloc
        payload = {"host": host_name, "key": INDEXNOW_KEY, "keyLocation": INDEXNOW_KEY_LOCATION, "urlList": urls_to_test}
        req = urllib.request.Request(INDEXNOW_ENDPOINT, data=json.dumps(payload).encode("utf-8"), headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=12) as resp:
            print(f"[+] IndexNow Submission Status: HTTP {resp.status}")
    except Exception as e:
        print(f"[!] IndexNow Note: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["all", "build", "verify"], default="all")
    args = parser.parse_args()

    if args.mode == "build":
        run_build_phase()
    elif args.mode == "verify":
        run_verification_phase()
    else:
        run_build_phase()
        time.sleep(2)
        run_verification_phase()
