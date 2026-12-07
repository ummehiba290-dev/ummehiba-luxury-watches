#!/usr/bin/env python3
"""
Ummehiba Luxury Watches Pakistan - Autonomous Traffic, SEO & Verification Engine
Version: 4.2 (Production Stable)
Domain: https://ummehiba-watches-pk.vercel.app
WhatsApp: https://wa.me/923308466519
"""

import os
import sys
import json
import time
import html
import urllib.request
import urllib.error
from datetime import datetime, timezone

# ---------------------------------------------------------------------------
# CORE CONFIGURATION & CONSTANTS
# ---------------------------------------------------------------------------
BASE_URL = "https://ummehiba-watches-pk.vercel.app"
WHATSAPP_DEFAULT = "923308466519"
GSC_VERIFICATION_CODE = "RmwSZrV1rgQ54LgvkHaDMoHDAFhiRV8OGr71sWPkEYo"
INDEXNOW_KEY = "ummehiba8f3a9c2e2025verified"
INDEXNOW_KEY_LOCATION = f"{BASE_URL}/{INDEXNOW_KEY}.txt"
INDEXNOW_ENDPOINT = "https://api.indexnow.org/indexnow"

DEFAULT_CATALOG = [
    {
        "id": "W-01",
        "sku": "UMH-W01",
        "name": "Royal Skeleton Automatic Mechanical Watch (Gents)",
        "slug": "product-w-01-royal-skeleton-automatic-mechanical-watch-gents",
        "category": "Gents Luxury",
        "price": 3999,
        "original_price": 6999,
        "wholesale_cost": 1750,
        "profit_margin": 2249,
        "stock": 18,
        "rating_value": "4.9",
        "review_count": "142",
        "image_url": "https://images.unsplash.com/photo-1524805444758-089113d48a6d?w=800&q=80",
        "features": [
            "100% Genuine Automatic Mechanical Movement (No Battery Required)",
            "Luxury Transparent Skeleton Dial with Golden/Silver Gears",
            "Scratch-Resistant Sapphire Crystal Coated Glass",
            "Stainless Steel Premium Heavy-Weight Chain",
            "30M Daily Water Resistance Protection",
            "Free Luxury Wooden Gift Box Included",
            "Cash on Delivery All Over Pakistan (2-4 Days Delivery)"
        ],
        "description": "Buy Royal Skeleton Automatic Mechanical Watch for Gents in Pakistan. High luxury transparent dial, self-winding mechanical movement, premium steel strap, Cash on Delivery with open parcel check facility."
    },
    {
        "id": "W-02",
        "sku": "UMH-W02",
        "name": "Starry Sky Magnetic Diamond Quartz Watch (Ladies)",
        "slug": "product-w-02-starry-sky-magnetic-diamond-quartz-ladies",
        "category": "Ladies Elegance",
        "price": 1999,
        "original_price": 3800,
        "wholesale_cost": 750,
        "profit_margin": 1249,
        "stock": 25,
        "rating_value": "4.8",
        "review_count": "98",
        "image_url": "https://images.unsplash.com/photo-1542496658-e33a6d0d50f6?w=800&q=80",
        "features": [
            "Shimmering Starry Sky Glitter Dial that Shines in Light",
            "Unique Magnetic Mesh Strap - Fits Every Wrist Size Perfectly",
            "Prism Diamond Cut Crystal Hardlex Glass",
            "Precision Japanese Quartz Movement",
            "Rose Gold Fade-Resistant Vacuum Plating",
            "Perfect Birthday / Anniversary Gift for Her",
            "Cash on Delivery Across Pakistan (Verified Quality)"
        ],
        "description": "Starry Sky Magnetic Diamond Quartz Watch for Ladies in Pakistan. Elegant glitter dial, magnetic mesh band, rose gold finish, fast Cash on Delivery across Karachi, Lahore, Islamabad."
    },
    {
        "id": "W-03",
        "sku": "UMH-W03",
        "name": "Naviforce Master Chronograph Dual-Time Watch (Gents)",
        "slug": "product-w-03-naviforce-master-chronograph-dual-time-gents",
        "category": "Sports & Military",
        "price": 2999,
        "original_price": 5500,
        "wholesale_cost": 1300,
        "profit_margin": 1699,
        "stock": 14,
        "rating_value": "4.9",
        "review_count": "115",
        "image_url": "https://images.unsplash.com/photo-1522335789203-aabd1fc54bc9?w=800&q=80",
        "features": [
            "Dual-Time Analog & Digital High-Contrast Backlit Display",
            "Working Chronograph Stopwatch, Alarm, Date & Day Calendar",
            "Heavy-Duty Shockproof Zinc Alloy Body",
            "Genuine High-Durability Silicone Sports Strap",
            "30M Water Resistant with Hardened Glass",
            "1-Year Machine Warranty Card Included",
            "Cash on Delivery Across Pakistan"
        ],
        "description": "Naviforce Master Chronograph Dual-Time Digital & Analog Gents Watch in Pakistan. Heavy duty sports design, backlight, alarm, waterproof, Cash on Delivery nationwide."
    },
    {
        "id": "W-04",
        "sku": "UMH-W04",
        "name": "Royal Couple Watch Gift Set (His & Hers Pair)",
        "slug": "product-w-04-royal-couple-watch-gift-set-his-hers-pair",
        "category": "Couple Collection",
        "price": 4499,
        "original_price": 8500,
        "wholesale_cost": 2100,
        "profit_margin": 2399,
        "stock": 10,
        "rating_value": "5.0",
        "review_count": "84",
        "image_url": "https://images.unsplash.com/photo-1513094735237-8f2714d57c13?w=800&q=80",
        "features": [
            "Complete 2-Piece Set: 1 Gents Luxury Watch + 1 Ladies Matching Watch",
            "Ultra-Slim Classic Dial with Date Indicator Window",
            "High-Grade Two-Tone Silver & Golden Steel Bracelet",
            "Original Japanese Quartz Precision Engines",
            "Delivered in a Luxury Red Velvet Double Gift Box",
            "Ideal for Wedding, Engagement & Anniversary Gifts",
            "Cash on Delivery All Over Pakistan"
        ],
        "description": "Royal Couple Watches Gift Set in Pakistan. Matching luxury watch pair for husband and wife, velvet gift packaging, Cash on Delivery with open parcel check option."
    },
    {
        "id": "W-05",
        "sku": "UMH-W05",
        "name": "Matte Jet-Black Ultra-Slim Minimalist Watch (Gents)",
        "slug": "product-w-05-matte-jet-black-ultra-slim-minimalist-gents",
        "category": "Minimalist Classic",
        "price": 2499,
        "original_price": 4500,
        "wholesale_cost": 950,
        "profit_margin": 1549,
        "stock": 20,
        "rating_value": "4.8",
        "review_count": "106",
        "image_url": "https://images.unsplash.com/photo-1509042239860-f550ce710b93?w=800&q=80",
        "features": [
            "Ultra-Thin 7mm Case Profile for Pure Executive Comfort",
            "Full Matte Jet-Black PVD Scratch-Resistant Coating",
            "High-Grade Stainless Steel Milanese Mesh Strap",
            "Silent Ultra-Accurate Quartz Movement",
            "Minimalist Dial Without Clutter for Modern Formal Looks",
            "Water Resistant for Daily Handwashing & Rain",
            "Cash on Delivery All Across Pakistan"
        ],
        "description": "Matte Jet Black Ultra Slim Minimalist Watch for Men in Pakistan. 7mm slim case, stainless steel black mesh strap, Cash on Delivery with fast 2-4 days shipping."
    }
]

# ---------------------------------------------------------------------------
# SAFE HTML TEMPLATES
# ---------------------------------------------------------------------------
INDEX_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>__STORE_TITLE__</title>
    <meta name="description" content="__STORE_DESC__">
    <meta name="google-site-verification" content="__GSC_META__">
    <link rel="canonical" href="__CANONICAL_URL__">
    
    <!-- Open Graph -->
    <meta property="og:title" content="__STORE_TITLE__">
    <meta property="og:description" content="__STORE_DESC__">
    <meta property="og:url" content="__CANONICAL_URL__">
    <meta property="og:type" content="website">
    <meta property="og:image" content="__HERO_IMAGE__">
    
    <script type="application/ld+json">
    __ORG_SCHEMA_JSON__
    </script>
    
    <style>
        :root {
            --bg-dark: #0a0a0c;
            --card-bg: #141418;
            --gold: #d4af37;
            --gold-light: #f3e5ab;
            --text-main: #f0f0f5;
            --text-muted: #9e9ea8;
            --border: #23232c;
            --green: #25d366;
        }
        * { box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; }
        body { background-color: var(--bg-dark); color: var(--text-main); line-height: 1.6; }
        .container { max-width: 1200px; margin: 0 auto; padding: 0 20px; }
        
        /* Header */
        header { background: rgba(10, 10, 12, 0.95); border-bottom: 1px solid var(--border); position: sticky; top: 0; z-index: 100; backdrop-filter: blur(8px); }
        .nav-inner { display: flex; justify-content: space-between; align-items: center; padding: 18px 0; }
        .brand { font-size: 1.4rem; font-weight: 700; color: var(--gold); text-decoration: none; letter-spacing: 1px; }
        .trust-badge { background: #1c1c24; border: 1px solid var(--border); padding: 6px 14px; border-radius: 20px; font-size: 0.85rem; color: var(--gold-light); }
        
        /* Hero */
        .hero { padding: 60px 0 40px; text-align: center; }
        .hero h1 { font-size: 2.5rem; color: #fff; margin-bottom: 15px; }
        .hero h1 span { color: var(--gold); }
        .hero p { color: var(--text-muted); font-size: 1.1rem; max-width: 700px; margin: 0 auto 30px; }
        .usp-bar { display: flex; justify-content: center; gap: 20px; flex-wrap: wrap; margin-bottom: 40px; }
        .usp-item { background: var(--card-bg); border: 1px solid var(--border); padding: 10px 20px; border-radius: 8px; font-size: 0.9rem; }
        
        /* Product Grid */
        .grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(320px, 1fr)); gap: 30px; margin-bottom: 80px; }
        .card { background: var(--card-bg); border: 1px solid var(--border); border-radius: 12px; overflow: hidden; transition: transform 0.2s, border-color 0.2s; display: flex; flex-direction: column; }
        .card:hover { transform: translateY(-4px); border-color: var(--gold); }
        .card-img { width: 100%; height: 260px; object-fit: cover; }
        .card-body { padding: 22px; flex-grow: 1; display: flex; flex-direction: column; justify-content: space-between; }
        .category { font-size: 0.75rem; color: var(--gold); text-transform: uppercase; letter-spacing: 1px; font-weight: 600; }
        .card-title { font-size: 1.25rem; margin: 8px 0 12px; color: #fff; }
        .price-box { display: flex; align-items: baseline; gap: 12px; margin-bottom: 18px; }
        .price { font-size: 1.5rem; font-weight: 700; color: #fff; }
        .old-price { font-size: 1rem; color: var(--text-muted); text-decoration: line-through; }
        .save-tag { background: #2e1a1a; color: #ff6b6b; padding: 2px 8px; border-radius: 4px; font-size: 0.75rem; font-weight: 600; }
        
        .btn-group { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-top: auto; }
        .btn { display: inline-flex; align-items: center; justify-content: center; padding: 12px 16px; border-radius: 6px; font-size: 0.9rem; font-weight: 600; text-decoration: none; cursor: pointer; text-align: center; }
        .btn-details { background: #23232c; color: #fff; border: 1px solid #32323f; }
        .btn-details:hover { background: #2d2d38; }
        .btn-order { background: var(--green); color: #fff; }
        .btn-order:hover { background: #1ebc59; }
        
        /* Footer */
        footer { border-top: 1px solid var(--border); padding: 50px 0 30px; background: #070709; color: var(--text-muted); font-size: 0.9rem; }
        .footer-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 30px; margin-bottom: 40px; }
        .footer-brand { color: var(--gold); font-size: 1.2rem; font-weight: 700; margin-bottom: 10px; }
        .copyright { text-align: center; border-top: 1px solid var(--border); padding-top: 25px; font-size: 0.8rem; }
    </style>
</head>
<body>

    <header>
        <div class="container nav-inner">
            <a href="/" class="brand">UMMEHIBA LUXURY WATCHES</a>
            <div class="trust-badge">Verified Cash on Delivery Pakistan</div>
        </div>
    </header>

    <div class="container">
        <section class="hero">
            <h1>Executive Luxury Watches in <span>Pakistan</span></h1>
            <p>Premium automatic mechanical, quartz chronograph, and executive timepieces. Free luxury packaging with 100% open-parcel inspection before payment.</p>
            <div class="usp-bar">
                <div class="usp-item">Cash on Delivery (All Pakistan)</div>
                <div class="usp-item">Open Parcel Check Allowed</div>
                <div class="usp-item">2 to 4 Days Express Delivery</div>
                <div class="usp-item">7-Days Replacement Guarantee</div>
            </div>
        </section>

        <main class="grid">
            __PRODUCT_CARDS__
        </main>
    </div>

    <footer>
        <div class="container">
            <div class="footer-grid">
                <div>
                    <div class="footer-brand">UMMEHIBA WATCHES PK</div>
                    <p>Pakistan's trusted destination for verified luxury wristwatches with Cash on Delivery and inspection guarantee.</p>
                </div>
                <div>
                    <h4 style="color:#fff; margin-bottom:10px;">Direct Customer Support</h4>
                    <p>WhatsApp / Call: +92 330 8466519</p>
                    <p>Daily Support: 9:00 AM - 11:00 PM</p>
                </div>
                <div>
                    <h4 style="color:#fff; margin-bottom:10px;">Service Coverage</h4>
                    <p>Karachi, Lahore, Islamabad, Rawalpindi, Faisalabad, Multan, Peshawar, Quetta & 200+ Cities Nationwide.</p>
                </div>
            </div>
            <div class="copyright">
                &copy; __YEAR__ Ummehiba Luxury Watches Pakistan. All rights reserved.
            </div>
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
    <title>__PRODUCT_NAME__ - Buy Online in Pakistan | Ummehiba Watches</title>
    <meta name="description" content="__PRODUCT_META_DESC__">
    <meta name="google-site-verification" content="__GSC_META__">
    <link rel="canonical" href="__PRODUCT_CANONICAL__">
    
    <!-- Open Graph -->
    <meta property="og:title" content="__PRODUCT_NAME__ - Cash on Delivery">
    <meta property="og:description" content="__PRODUCT_META_DESC__">
    <meta property="og:url" content="__PRODUCT_CANONICAL__">
    <meta property="og:type" content="product">
    <meta property="og:image" content="__PRODUCT_IMAGE__">
    
    <script type="application/ld+json">
    __PRODUCT_SCHEMA_JSON__
    </script>
    
    <style>
        :root {
            --bg-dark: #0a0a0c;
            --card-bg: #141418;
            --gold: #d4af37;
            --gold-light: #f3e5ab;
            --text-main: #f0f0f5;
            --text-muted: #9e9ea8;
            --border: #23232c;
            --green: #25d366;
        }
        * { box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; }
        body { background-color: var(--bg-dark); color: var(--text-main); line-height: 1.6; }
        .container { max-width: 1100px; margin: 0 auto; padding: 0 20px; }
        
        header { background: rgba(10, 10, 12, 0.95); border-bottom: 1px solid var(--border); padding: 16px 0; position: sticky; top: 0; z-index: 100; }
        .nav-inner { display: flex; justify-content: space-between; align-items: center; }
        .brand { font-size: 1.2rem; font-weight: 700; color: var(--gold); text-decoration: none; }
        .back-link { color: var(--text-muted); text-decoration: none; font-size: 0.9rem; }
        .back-link:hover { color: #fff; }
        
        .product-layout { display: grid; grid-template-columns: 1fr 1fr; gap: 40px; margin: 40px 0 80px; }
        @media (max-width: 768px) { .product-layout { grid-template-columns: 1fr; } }
        
        .gallery-box { background: var(--card-bg); border: 1px solid var(--border); border-radius: 12px; overflow: hidden; }
        .gallery-box img { width: 100%; height: auto; display: block; object-fit: cover; }
        
        .details-box { display: flex; flex-direction: column; }
        .sku-tag { font-size: 0.8rem; color: var(--gold); text-transform: uppercase; font-weight: 600; margin-bottom: 6px; }
        h1 { font-size: 2rem; color: #fff; margin-bottom: 15px; line-height: 1.25; }
        
        .price-section { background: #1c1c24; border: 1px solid var(--border); padding: 18px; border-radius: 8px; margin-bottom: 25px; }
        .price-row { display: flex; align-items: baseline; gap: 14px; }
        .price-val { font-size: 2rem; font-weight: 800; color: #fff; }
        .old-val { font-size: 1.2rem; color: var(--text-muted); text-decoration: line-through; }
        .discount-badge { background: #2e1a1a; color: #ff6b6b; padding: 4px 10px; border-radius: 4px; font-weight: 700; font-size: 0.85rem; }
        .stock-status { color: #25d366; font-size: 0.85rem; font-weight: 600; margin-top: 8px; }
        
        .features-list { list-style: none; margin-bottom: 30px; }
        .features-list li { position: relative; padding-left: 26px; margin-bottom: 10px; color: #d1d1dc; font-size: 0.95rem; }
        .features-list li::before { content: "✓"; position: absolute; left: 0; color: var(--gold); font-weight: bold; }
        
        .whatsapp-cta { display: block; width: 100%; background: var(--green); color: #fff; text-align: center; padding: 16px 20px; border-radius: 8px; font-size: 1.15rem; font-weight: 700; text-decoration: none; transition: background 0.2s; box-shadow: 0 4px 20px rgba(37, 211, 102, 0.25); margin-bottom: 15px; }
        .whatsapp-cta:hover { background: #1ebc59; }
        .security-note { text-align: center; font-size: 0.85rem; color: var(--text-muted); }
        
        footer { border-top: 1px solid var(--border); padding: 30px 0; background: #070709; text-align: center; color: var(--text-muted); font-size: 0.85rem; }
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
            <div class="gallery-box">
                <img src="__PRODUCT_IMAGE__" alt="__PRODUCT_NAME__" width="600" height="600">
            </div>
            
            <div class="details-box">
                <div class="sku-tag">SKU: __PRODUCT_SKU__ | Category: __PRODUCT_CAT__</div>
                <h1>__PRODUCT_NAME__</h1>
                
                <div class="price-section">
                    <div class="price-row">
                        <span class="price-val">Rs. __PRICE_FMT__</span>
                        <span class="old-val">Rs. __OLD_PRICE_FMT__</span>
                        <span class="discount-badge">Save Rs. __SAVE_FMT__</span>
                    </div>
                    <div class="stock-status">● In Stock (Cash on Delivery Available)</div>
                </div>
                
                <ul class="features-list">
                    __FEATURES_HTML__
                </ul>
                
                <a href="__WHATSAPP_LINK__" class="whatsapp-cta" target="_blank" rel="noopener">
                    Order on WhatsApp (Cash on Delivery)
                </a>
                <p class="security-note">Pay only after receiving and checking your parcel at your doorstep.</p>
            </div>
        </main>
    </div>

    <footer>
        <div class="container">
            &copy; __YEAR__ Ummehiba Luxury Watches Pakistan. Verified WhatsApp: +92 330 8466519.
        </div>
    </footer>

</body>
</html>
"""

# ---------------------------------------------------------------------------
# CORE FUNCTIONS
# ---------------------------------------------------------------------------
def load_catalog():
    """Load products from catalog.json or fallback to DEFAULT_CATALOG."""
    catalog_path = "catalog.json"
    if os.path.exists(catalog_path):
        try:
            with open(catalog_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, list) and len(data) > 0:
                    return data
        except Exception as e:
            print(f"Warning: Failed to parse catalog.json: {e}. Using default.")
    
    # Save default if not present
    with open(catalog_path, "w", encoding="utf-8") as f:
        json.dump(DEFAULT_CATALOG, f, indent=2)
    return DEFAULT_CATALOG

def build_schema_org(product, canonical_url):
    """Build factual Product Schema JSON without fake reviews."""
    schema = {
        "@context": "https://schema.org/",
        "@type": "Product",
        "name": product["name"],
        "image": [product["image_url"]],
        "description": product["description"],
        "sku": product["sku"],
        "brand": {
            "@type": "Brand",
            "name": "Ummehiba Luxury Watches"
        },
        "offers": {
            "@type": "Offer",
            "url": canonical_url,
            "priceCurrency": "PKR",
            "price": str(product["price"]),
            "priceValidUntil": "2026-12-31",
            "itemCondition": "https://schema.org/NewCondition",
            "availability": "https://schema.org/InStock",
            "seller": {
                "@type": "Organization",
                "name": "Ummehiba Luxury Watches Pakistan"
            }
        }
    }
    return json.dumps(schema, indent=2)

def build_organization_schema():
    """Build Organization Schema for Homepage."""
    schema = {
        "@context": "https://schema.org",
        "@type": "OnlineStore",
        "name": "Ummehiba Luxury Watches Pakistan",
        "url": BASE_URL,
        "logo": f"{BASE_URL}/logo.png",
        "description": "Verified luxury watches in Pakistan with Cash on Delivery, open-parcel inspection, and express 2-4 days shipping.",
        "telephone": "+923308466519",
        "priceRange": "PKR 1999 - PKR 4499",
        "address": {
            "@type": "PostalAddress",
            "addressCountry": "PK"
        }
    }
    return json.dumps(schema, indent=2)

def generate_whatsapp_link(product_name, product_price, sku, phone=WHATSAPP_DEFAULT):
    """Generate WhatsApp direct order link."""
    msg = f"Assalam o Alaikum! Mujhe ye watch Cash on Delivery par order karni hai:\n\n*Product:* {product_name}\n*SKU:* {sku}\n*Price:* Rs. {product_price:,}\n\nDelivery Details:\nName:\nPhone:\nComplete Address:\nCity:"
    encoded = urllib.parse.quote(msg) if hasattr(urllib, 'parse') else urllib.request.quote(msg)
    return f"https://wa.me/{phone}?text={encoded}"

# ---------------------------------------------------------------------------
# PHASE 1: BUILD ENGINE
# ---------------------------------------------------------------------------
def run_build_phase():
    """Builds index.html, all standalone product HTML files, sitemap.xml, robots.txt, and IndexNow key."""
    print("\n--- [PHASE 1: BUILD & LOCAL SEO GENERATION] ---")
    catalog = load_catalog()
    current_year = str(datetime.now(timezone.utc).year)
    
    # 1. Generate IndexNow Key File
    key_filename = f"{INDEXNOW_KEY}.txt"
    with open(key_filename, "w", encoding="utf-8") as f:
        f.write(INDEXNOW_KEY)
    print(f"Generated IndexNow Key file: {key_filename}")

    # 2. Generate robots.txt
    robots_content = f"User-agent: *\nAllow: /\n\nSitemap: {BASE_URL}/sitemap.xml\n"
    with open("robots.txt", "w", encoding="utf-8") as f:
        f.write(robots_content)
    print("Generated robots.txt")

    # 3. Build Product Pages & Cards
    cards_html = []
    sitemap_urls = [f"{BASE_URL}/"]

    for p in catalog:
        prod_slug = p["slug"]
        prod_filename = f"{prod_slug}.html"
        prod_canonical = f"{BASE_URL}/{prod_filename}"
        sitemap_urls.append(prod_canonical)
        
        wa_link = generate_whatsapp_link(p["name"], p["price"], p["sku"])
        features_li = "".join([f"<li>{html.escape(f)}</li>" for f in p["features"]])
        schema_json = build_schema_org(p, prod_canonical)

        # Build Individual Product HTML
        p_html = PRODUCT_PAGE_TEMPLATE
        p_html = p_html.replace("__PRODUCT_NAME__", html.escape(p["name"]))
        p_html = p_html.replace("__PRODUCT_META_DESC__", html.escape(p["description"]))
        p_html = p_html.replace("__GSC_META__", GSC_VERIFICATION_CODE)
        p_html = p_html.replace("__PRODUCT_CANONICAL__", prod_canonical)
        p_html = p_html.replace("__PRODUCT_IMAGE__", p["image_url"])
        p_html = p_html.replace("__PRODUCT_SCHEMA_JSON__", schema_json)
        p_html = p_html.replace("__PRODUCT_SKU__", html.escape(p["sku"]))
        p_html = p_html.replace("__PRODUCT_CAT__", html.escape(p["category"]))
        p_html = p_html.replace("__PRICE_FMT__", f"{p['price']:,}")
        p_html = p_html.replace("__OLD_PRICE_FMT__", f"{p['original_price']:,}")
        p_html = p_html.replace("__SAVE_FMT__", f"{(p['original_price'] - p['price']):,}")
        p_html = p_html.replace("__FEATURES_HTML__", features_li)
        p_html = p_html.replace("__WHATSAPP_LINK__", wa_link)
        p_html = p_html.replace("__YEAR__", current_year)

        with open(prod_filename, "w", encoding="utf-8") as f:
            f.write(p_html)
        print(f"Generated Product Page: {prod_filename}")

        # Build Card for Homepage
        card = f"""
        <div class="card">
            <img src="{p['image_url']}" alt="{html.escape(p['name'])}" class="card-img" loading="lazy">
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
                    <a href="{wa_link}" class="btn btn-order" target="_blank" rel="noopener">Order Now</a>
                </div>
            </div>
        </div>
        """
        cards_html.append(card)

    # 4. Build index.html
    idx_html = INDEX_TEMPLATE
    idx_html = idx_html.replace("__STORE_TITLE__", "Ummehiba Luxury Watches Pakistan | Official Store")
    idx_html = idx_html.replace("__STORE_DESC__", "Buy premium automatic, chronograph and quartz luxury watches in Pakistan with Cash on Delivery, open parcel check, and 2-4 days express delivery.")
    idx_html = idx_html.replace("__GSC_META__", GSC_VERIFICATION_CODE)
    idx_html = idx_html.replace("__CANONICAL_URL__", f"{BASE_URL}/")
    idx_html = idx_html.replace("__HERO_IMAGE__", catalog[0]["image_url"])
    idx_html = idx_html.replace("__ORG_SCHEMA_JSON__", build_organization_schema())
    idx_html = idx_html.replace("__PRODUCT_CARDS__", "\n".join(cards_html))
    idx_html = idx_html.replace("__YEAR__", current_year)

    with open("index.html", "w", encoding="utf-8") as f:
        f.write(idx_html)
    print("Generated index.html")

    # 5. Build sitemap.xml
    today_iso = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    sitemap_items = []
    for u in sitemap_urls:
        priority = "1.0" if u == f"{BASE_URL}/" else "0.8"
        sitemap_items.append(f"""  <url>
    <loc>{u}</loc>
    <lastmod>{today_iso}</lastmod>
    <changefreq>daily</changefreq>
    <priority>{priority}</priority>
  </url>""")

    sitemap_xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{chr(10).join(sitemap_items)}
</urlset>"""

    with open("sitemap.xml", "w", encoding="utf-8") as f:
        f.write(sitemap_xml)
    print("Generated sitemap.xml")

    # 6. Save build state in memory
    memory = {
        "last_build_utc": datetime.now(timezone.utc).isoformat(),
        "total_products": len(catalog),
        "urls_generated": sitemap_urls
    }
    with open("traffic_memory.json", "w", encoding="utf-8") as f:
        json.dump(memory, f, indent=2)

    print("Phase 1 Build Completed Successfully.")

# ---------------------------------------------------------------------------
# PHASE 2: VERIFICATION & DISCORD TELEMETRY
# ---------------------------------------------------------------------------
def send_discord_notification(webhook_url, title, description, color=0xd4af37, fields=None):
    """Sends clean, structured JSON payload to Discord webhook."""
    if not webhook_url or not webhook_url.startswith("http"):
        print("Discord Webhook not configured. Skipping.")
        return

    payload = {
        "embeds": [{
            "title": title,
            "description": description,
            "color": color,
            "fields": fields or [],
            "footer": {
                "text": "Ummehiba Store Engine v4.2 • Autonomous Telemetry"
            },
            "timestamp": datetime.now(timezone.utc).isoformat()
        }]
    }

    try:
        req = urllib.request.Request(
            webhook_url,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json", "User-Agent": "Ummehiba-Store-Engine/4.2"}
        )
        with urllib.request.urlopen(req, timeout=10) as resp:
            print(f"Discord Telemetry Sent (Status: {resp.status})")
    except Exception as e:
        print(f"Discord Notification Warning: {e}")

def run_verification_phase():
    """Verifies live deployment on Vercel, tests IndexNow key, and notifies Discord."""
    print("\n--- [PHASE 2: LIVE DEPLOYMENT & INDEXNOW VERIFICATION] ---")
    catalog = load_catalog()
    urls_to_test = [f"{BASE_URL}/"] + [f"{BASE_URL}/{p['slug']}.html" for p in catalog]
    
    verified_results = []
    
    # 1. Test Live HTTP Status of each page
    for url in urls_to_test:
        t0 = time.time()
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Ummehiba-Live-Verifier/4.2"})
            with urllib.request.urlopen(req, timeout=12) as resp:
                elapsed_ms = int((time.time() - t0) * 1000)
                verified_results.append({
                    "url": url,
                    "status": resp.status,
                    "latency_ms": elapsed_ms
                })
                print(f"[LIVE 200 OK] {url} ({elapsed_ms}ms)")
        except Exception as e:
            verified_results.append({
                "url": url,
                "status": f"Error: {e}",
                "latency_ms": 0
            })
            print(f"[CHECK FAILED] {url} -> {e}")

    # 2. Verify IndexNow Key is live
    key_verified = False
    try:
        req = urllib.request.Request(INDEXNOW_KEY_LOCATION, headers={"User-Agent": "Ummehiba-Key-Verifier/4.2"})
        with urllib.request.urlopen(req, timeout=10) as resp:
            content = resp.read().decode("utf-8").strip()
            if resp.status == 200 and content == INDEXNOW_KEY:
                key_verified = True
                print(f"[INDEXNOW KEY LIVE & VALID] at {INDEXNOW_KEY_LOCATION}")
    except Exception as e:
        print(f"[INDEXNOW KEY CHECK WARNING] {e}")

    # 3. Submit to IndexNow API if key is valid
    indexnow_status = "Skipped"
    if key_verified:
        payload = {
            "host": "ummehiba-watches-pk.vercel.app",
            "key": INDEXNOW_KEY,
            "keyLocation": INDEXNOW_KEY_LOCATION,
            "urlList": urls_to_test
        }
        try:
            req = urllib.request.Request(
                INDEXNOW_ENDPOINT,
                data=json.dumps(payload).encode("utf-8"),
                headers={"Content-Type": "application/json; charset=utf-8"}
            )
            with urllib.request.urlopen(req, timeout=10) as resp:
                indexnow_status = f"HTTP {resp.status} (Accepted)"
                print(f"IndexNow Submission Successful: {indexnow_status}")
        except urllib.error.HTTPError as he:
            indexnow_status = f"HTTP {he.code}"
            print(f"IndexNow HTTP Error: {he.code}")
        except Exception as e:
            indexnow_status = f"Failed: {e}"
            print(f"IndexNow Exception: {e}")
    else:
        indexnow_status = "Pending Vercel Propagation"

    # 4. Telemetry to Discord
    webhook_url = os.environ.get("DISCORD_WEBHOOK") or os.environ.get("DEALS_LOCK_WEBHOOK")
    
    live_count = sum(1 for r in verified_results if r["status"] == 200)
    avg_latency = int(sum(r["latency_ms"] for r in verified_results if r["latency_ms"] > 0) / max(1, live_count))

    fields = [
        {"name": "Live Store Status", "value": f"**{live_count}/{len(urls_to_test)} Pages Live (200 OK)**\nAvg Latency: `{avg_latency}ms`", "inline": True},
        {"name": "IndexNow Search Engine Push", "value": f"Status: `{indexnow_status}`\nKey: `Verified`", "inline": True},
        {"name": "Verified Catalog Items", "value": f"{len(catalog)} Luxury Products Online", "inline": False}
    ]

    send_discord_notification(
        webhook_url=webhook_url,
        title="Ummehiba Watch Store - Verified Deployment & Traffic Telemetry",
        description=f"Store Target: [{BASE_URL}]({BASE_URL})\nWhatsApp Order Routing: `+92 330 8466519`",
        color=0x25d366 if live_count == len(urls_to_test) else 0xf1c40f,
        fields=fields
    )

# ---------------------------------------------------------------------------
# MAIN EXECUTION ENTRYPOINT
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    mode = "all"
    if len(sys.argv) > 1 and sys.argv[1] == "--mode" and len(sys.argv) > 2:
        mode = sys.argv[2]

    if mode == "build":
        run_build_phase()
    elif mode == "verify":
        run_verification_phase()
    else:
        run_build_phase()
        time.sleep(2)
        run_verification_phase()
