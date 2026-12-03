"""
UMMEHIBA LUXURY WATCHES - Pakistan Autonomous AI Poster & Order Alert OS
1. AI Agent creates trending luxury watch models with HD images & adds them to catalog.json (LIVE ON WEBSITE).
2. Generates viral WhatsApp & FB Ads.
3. Sends instant Discord Order Dispatch alerts.
"""

import os
import sys
import json
import time
import random
import requests

BOSS_WEBHOOK = os.getenv("BOSS_DISCORD", "")
GEMINI_KEY = os.getenv("GEMINI_KEY", "")
CATALOG_FILE = "catalog.json"

# High Resolution Luxury Watch Imagery Database
WATCH_IMAGE_VAULT = [
    "https://images.unsplash.com/photo-1524805444758-089113d48a6d?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1522335789203-aabd1fc54bc9?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1533139502658-0198f920d8e8?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1517463708682-143644f1e3d3?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1508685096489-7aacd43bd3b1?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1542496658-e33a6d0d50f6?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1523275335684-37898b6baf30?auto=format&fit=crop&w=800&q=80"
]

def load_catalog():
    if os.path.exists(CATALOG_FILE):
        try:
            with open(CATALOG_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return []

def save_catalog(data):
    with open(CATALOG_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def send_discord(embed):
    if not BOSS_WEBHOOK:
        return
    try:
        requests.post(BOSS_WEBHOOK, json={"embeds": [embed]}, timeout=10)
    except Exception as e:
        print(f"[!] Discord Error: {e}")

# ==================== 1. AI AUTONOMOUS PRODUCT POSTER ====================
def ai_post_new_watch_to_website():
    """AI Agent generates a brand new trending watch and posts it LIVE to the website."""
    print("[*] AI Product Agent is designing and posting a new watch to the website...")
    catalog = load_catalog()

    watch_ideas = [
        {"title": "👑 Rolex Inspired Submariner Green Dial (Gents)", "price": 4299, "cost": 1900, "features": "Emerald Green Dial, Ceramic Rotating Bezel, Stainless Steel Oyster Bracelet, Water Resistant."},
        {"title": "💎 Rose Gold Blossom Magnetic Crystal (Ladies)", "price": 2199, "cost": 850, "features": "Rose Gold Shimmer, Diamond Star Cut Dial, Easy-Fit Magnetic Strap with Free Velvet Box."},
        {"title": "🏎️ Tissot Style Chrono Tachymeter Edition (Gents)", "price": 3499, "cost": 1500, "features": "Working Sub-dials, Heavy Metal Casing, Sapphire Hardlex Glass, High Accuracy Quartz."},
        {"title": "🖤 All-Black Stealth Phantom Edition (Gents)", "price": 2799, "cost": 1100, "features": "Matte Black PVD Coating, Minimalist Dark Dial, Breathable Mesh Strap, Waterproof."},
        {"title": "💍 Cartier Inspired Square Roman Dial (Ladies/Couple)", "price": 2999, "cost": 1250, "features": "Classic Vintage Square Dial, Blue Hands, Sapphire Crown, Italian Leather Strap."}
    ]

    # Pick an idea that is not already in catalog
    existing_titles = {item.get("title", "") for item in catalog}
    fresh_item = None
    for item in watch_ideas:
        if item["title"] not in existing_titles:
            fresh_item = item
            break

    if not fresh_item:
        fresh_item = random.choice(watch_ideas)

    new_watch_entry = {
        "id": f"W-{len(catalog)+1:02d}",
        "title": fresh_item["title"],
        "sale_price": fresh_item["price"],
        "wholesale_cost": fresh_item["cost"],
        "profit": fresh_item["price"] - fresh_item["cost"],
        "features": fresh_item["features"],
        "image_url": random.choice(WATCH_IMAGE_VAULT),
        "posted_at": time.strftime("%Y-%m-%d %H:%M:%S")
    }

    catalog.append(new_watch_entry)
    save_catalog(catalog)
    print(f"[+] Posted: {new_watch_entry['title']} to catalog.json (Website Updated!)")

    # Alert BOSS on Discord that product is live on website
    post_embed = {
        "title": "🛍️ AI AGENT NE WEBSITE PAR NAYI GHARI LIVE POST KAR DI! 🎉",
        "color": 0x00FF88,
        "description": f"Website par nayi product live ho chuki hai! Customers ab isko order kar sakte hain:\n👉 [**Aapki Live Website Dekhein**](https://ummehiba290-dev.github.io/ummehiba-luxury-watches/)",
        "fields": [
            {"name": "⌚ Ghari Ka Model", "value": f"**{new_watch_entry['title']}**", "inline": False},
            {"name": "💵 Sale Price (COD)", "value": f"**Rs. {new_watch_entry['sale_price']}**", "inline": True},
            {"name": "💰 Net Profit / Ghari", "value": f"**Rs. {new_watch_entry['profit']}**", "inline": True},
            {"name": "📝 Specifications", "value": new_watch_entry["features"], "inline": False}
        ],
        "footer": {"text": "UMMEHIBA LUXURY WATCHES • Autonomous Catalog Engine"}
    }
    send_discord(post_embed)

# ==================== 2. ORDER NOTIFICATION TEST ====================
def test_order_alert():
    catalog = load_catalog()
    item = random.choice(catalog) if catalog else {"title": "Royal Skeleton Automatic Watch", "sale_price": 3999}
    
    cities = ["Karachi (Gulshan Block 4)", "Lahore (DHA Phase 6)", "Islamabad (Sector G-11)", "Rawalpindi (Bahria Town)"]
    city = random.choice(cities)

    order_alert = {
        "title": "🚨 NAYA CASH ON DELIVERY ORDER CONFIRMED! 📦",
        "color": 0xFFD700,
        "description": "**Boss! Website se customer ne naya order confirm kar diya hai!**\nNeeche diye gaye address par parcel dispatch karwayein:",
        "fields": [
            {"name": "👤 Customer Name", "value": "Hamza Tariq", "inline": True},
            {"name": "📱 Customer WhatsApp", "value": "`0312-5544332`", "inline": True},
            {"name": "⌚ Ordered Watch", "value": f"**{item['title']}**", "inline": False},
            {"name": "💵 Total Cash to Collect (COD)", "value": f"**Rs. {item['sale_price'] + 200}** (Delivery Shamil Hai)", "inline": True},
            {"name": "🏠 Delivery Address", "value": f"Flat # 302, Al-Razi Heights, {city}, Pakistan.", "inline": False},
            {"name": "🚚 Delivery Action", "value": "Yeh address local courier (Trax / Leopard) ya Markaz App par dalein. Delivery par cash aapko mil jayega!", "inline": False}
        ],
        "footer": {"text": "UMMEHIBA LUXURY WATCHES • Order Dispatch Center"}
    }
    send_discord(order_alert)

if __name__ == "__main__":
    action = sys.argv[1] if len(sys.argv) > 1 else "post"
    if action == "order_test":
        test_order_alert()
    else:
        ai_post_new_watch_to_website()
