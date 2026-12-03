"""
UMMEHIBA LUXURY WATCHES - Pakistan Fast E-Commerce Engine
Generates Viral Social Media Ads, Facebook Marketplace Listings,
1-Tap WhatsApp Direct Ordering Links & Discord COD Order Dispatch Alerts.
"""

import os
import sys
import json
import random
import requests

BOSS_WEBHOOK = os.getenv("BOSS_DISCORD", "")
GEMINI_KEY = os.getenv("GEMINI_KEY", "")
WHATSAPP_NUMBER = os.getenv("WHATSAPP_NUMBER", "923000000000").replace("+", "").replace(" ", "").replace("-", "")

CATALOG_FILE = "catalog.json"

def load_catalog():
    if os.path.exists(CATALOG_FILE):
        try:
            with open(CATALOG_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return []

def send_discord(embed):
    if not BOSS_WEBHOOK:
        print("[!] BOSS_DISCORD webhook not configured.")
        return
    try:
        requests.post(BOSS_WEBHOOK, json={"embeds": [embed]}, timeout=12)
        print("[+] Discord notification delivered.")
    except Exception as e:
        print(f"[!] Discord Error: {e}")

def generate_daily_marketing():
    catalog = load_catalog()
    if not catalog:
        print("[!] No catalog found.")
        return

    # Pick 2 featured watches for the marketing cycle
    featured = random.sample(catalog, min(2, len(catalog)))
    
    for item in featured:
        order_msg = requests.utils.quote(f"Assalam-o-Alaikum! Mujhay ye {item['title']} (Rs. {item['sale_price']}) Cash on Delivery par order karni hai. Details share karein.")
        wa_link = f"https://wa.me/{WHATSAPP_NUMBER}?text={order_msg}"
        
        # 1. High-Converting FB & Instagram Ad Copy (Urdu + Roman Urdu)
        fb_ad = f"""🔥 **MEGA SALE: 50% OFF + FREE GIFT BOX!** 🇵🇰
✨ **{item['title']}**

💎 Shandar Quality, Royal Look aur Scratch-Proof Glass!
✅ 100% Water Resistant
✅ Chain: {item['strap']}
✅ Movement: {item['movement']}
🎁 **{item['freebies']} Bilkul FREE!**

💰 **Discounted Price: Rs. {item['sale_price']}** (COD All Pakistan)
🚚 **Pehle Parcel Khol Ke Check Karein, Phir Payment Dein!**

👉 **Order Karne Ke Liye Abhi WhatsApp Karein:**
{wa_link}"""

        # 2. OLX & Facebook Marketplace Template (Ready to Copy-Paste)
        marketplace_listing = f"""📌 Title: {item['title']} - Brand New (Cash on Delivery)
💵 Price: Rs. {item['sale_price']}
📍 Location: {item['target_cities'].split(',')[0]} (Delivery Available All Over Pakistan)
📝 Description:
Brand new sealed pack luxury watch. 
- Movement: {item['movement']}
- Condition: 10/10 Box Pack
- Delivery: 2-3 Days via TCS / Trax (Cash on Delivery)
- To Order: WhatsApp {WHATSAPP_NUMBER}"""

        embed = {
            "title": f"⌚ VIRAL AD & LISTING PACK | {item['title']}",
            "color": 0xF39C12,
            "description": f"Target Cities: **{item['target_cities']}**\nNeeche diye gaye ad ko direct Facebook, Instagram, OLX ya WhatsApp Status par copy-paste karein:",
            "fields": [
                {"name": "📢 Social Media Post (Facebook / Instagram / TikTok)", "value": f"```{fb_ad}```", "inline": False},
                {"name": "🏷️ OLX & Facebook Marketplace Ready Template", "value": f"```{marketplace_listing}```", "inline": False},
                {"name": "📲 1-Tap Customer Order Link", "value": f"[👉 Click Here to Test Customer WhatsApp Chat]({wa_link})", "inline": False},
                {"name": "💰 Profit Breakdown", "value": f"• Sale Price: **Rs. {item['sale_price']}**\n• Wholesale Cost: **Rs. {item['wholesale_cost']}**\n• **Aapka Net Munafa: Rs. {item['profit']}** per watch!", "inline": False}
            ],
            "footer": {"text": "UMMEHIBA LUXURY WATCHES • Pakistan Sales OS"}
        }
        send_discord(embed)

def test_order_alert():
    catalog = load_catalog()
    item = random.choice(catalog) if catalog else {"title": "Royal Skeleton Watch", "sale_price": 3999}
    
    sample_cities = ["Karachi (DHA Phase 6)", "Lahore (Gulberg 3)", "Islamabad (F-10/2)", "Faisalabad (Kohinoor City)"]
    city = random.choice(sample_cities)
    
    embed = {
        "title": "🚨 NAYA WATCH ORDER AAGAYA! (CASH ON DELIVERY) 📦",
        "color": 0x2ECC71,
        "description": "Customer ne details bhej di hain. Parcel dispatch karwayein:",
        "fields": [
            {"name": "👤 Customer Name", "value": "Bilal Ahmed", "inline": True},
            {"name": "📱 Customer WhatsApp", "value": "`0302-9876543`", "inline": True},
            {"name": "⌚ Ordered Watch", "value": f"**{item['title']}**", "inline": False},
            {"name": "💵 Total Bill (Collect Cash)", "value": f"**Rs. {item['sale_price']} + Rs. 200 Delivery**", "inline": True},
            {"name": "🏠 Delivery Address", "value": f"House 45-C, Street 8, Near Main Market, {city}, Pakistan", "inline": False},
            {"name": "🚚 Delivery Action", "value": "Courier (Trax / Leopard / PostEx) par booking dalein ya Markaz / Wholesale supplier se parcel customer ke address par bhijwayein.", "inline": False}
        ],
        "footer": {"text": "UMMEHIBA WATCH STORE • Dispatch Desk"}
    }
    send_discord(embed)

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "marketing"
    if mode == "order_test":
        test_order_alert()
    else:
        generate_daily_marketing()
