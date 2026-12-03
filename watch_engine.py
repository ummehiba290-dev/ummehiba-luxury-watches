"""
UMMEHIBA LUXURY WATCHES - Pakistan Autonomous Marketing & Order Engine
Generates Viral Urdu/English Marketing Ads and Sends Discord COD Dispatch Alerts.
"""

import os
import sys
import json
import random
import requests

BOSS_WEBHOOK = os.getenv("BOSS_DISCORD", "")
WHATSAPP_NUMBER = os.getenv("WHATSAPP_NUMBER", "923000000000").replace("+", "").replace(" ", "").replace("-", "")

WATCH_PRODUCTS = [
    {
        "name": "👑 Royal Skeleton Automatic (Gents)",
        "price": "Rs. 3,999",
        "old_price": "Rs. 6,999",
        "profit": "Rs. 2,200",
        "features": "Transparent mechanical body, self-winding, heavy chain",
        "cities": "Karachi, Lahore, Islamabad, Rawalpindi"
    },
    {
        "name": "💎 Starry Sky Diamond Mesh (Ladies)",
        "price": "Rs. 1,999",
        "old_price": "Rs. 3,800",
        "profit": "Rs. 1,250",
        "features": "Diamond cut crystal, magnetic strap, shimmer dial",
        "cities": "Lahore, Faisalabad, Multan, Karachi"
    },
    {
        "name": "🏎️ Naviforce Dual-Time Sports (Gents)",
        "price": "Rs. 2,999",
        "old_price": "Rs. 5,500",
        "profit": "Rs. 1,700",
        "features": "Heavy metal bezel, digital & analog display, shockproof",
        "cities": "Peshawar, Rawalpindi, Sialkot, Karachi"
    },
    {
        "name": "💍 Luxury Royal Couple Set (His & Hers)",
        "price": "Rs. 4,499",
        "old_price": "Rs. 8,500",
        "profit": "Rs. 2,400",
        "features": "2 Matching watches for wedding / anniversary gift",
        "cities": "Islamabad, Lahore, Karachi, Gujranwala"
    }
]

def send_discord(embed):
    if not BOSS_WEBHOOK:
        return
    try:
        requests.post(BOSS_WEBHOOK, json={"embeds": [embed]}, timeout=10)
    except Exception as e:
        print(f"[!] Discord Error: {e}")

def generate_daily_ads():
    print("[*] Generating Pakistan Watch Ads & Marketplace Pack...")
    item = random.choice(WATCH_PRODUCTS)

    order_link = f"https://wa.me/{WHATSAPP_NUMBER}?text=Assalam-o-Alaikum!_Mujhay_{requests.utils.quote(item['name'])}_Cash_On_Delivery_Chahiye"

    fb_ad = f"""🔥 **MEGA SALE: 50% OFF + FREE GIFT BOX!** 🇵🇰
✨ **{item['name']}**

💎 Shandar Royal Look, Scratch-Proof Hardlex Glass!
✅ 100% Water Resistant
✅ Free Luxury Gift Box Included
✅ **Pehle Parcel Khol Kar Check Karein, Phir Payment Dein!**

💰 **Discount Price: {item['price']}** (Original: ~~{item['old_price']}~~)
🚚 Cash on Delivery poore Pakistan mein mojood hai!

👉 **Order Karne Ke Liye WhatsApp Karein:**
{order_link}"""

    marketplace_template = f"""📌 Title: {item['name']} - Box Pack (Cash on Delivery)
💵 Price: {item['price']}
📍 Location: {item['cities'].split(',')[0]} (Delivery Available)
📝 Details: Brand new luxury watch with free gift box. 2 days delivery all over Pakistan. WhatsApp: {WHATSAPP_NUMBER}"""

    embed = {
        "title": f"⌚ DAILY WATCH MARKETING PACK | {item['name']}",
        "color": 0xD4AF37,
        "description": f"Target Cities: **{item['cities']}**\nNeeche diye gaye ad aur template ko use karein:",
        "fields": [
            {"name": "📢 Ready-To-Post Ad Copy", "value": f"```{fb_ad}```", "inline": False},
            {"name": "🏷️ Marketplace / OLX Template", "value": f"```{marketplace_template}```", "inline": False},
            {"name": "💰 Estimated Profit Per Piece", "value": f"**{item['profit']} NET PROFIT**", "inline": True},
            {"name": "📲 1-Tap Customer Order Link", "value": f"[Click to Test WhatsApp Order]({order_link})", "inline": True}
        ],
        "footer": {"text": "UMMEHIBA LUXURY WATCHES • Marketing OS"}
    }
    send_discord(embed)

def test_order_alert():
    item = random.choice(WATCH_PRODUCTS)
    cities = ["Karachi (Gulshan-e-Iqbal)", "Lahore (DHA Phase 5)", "Islamabad (Sector F-8)", "Rawalpindi (Saddar)"]
    city = random.choice(cities)

    order_alert = {
        "title": "🚨 NAYA CASH ON DELIVERY ORDER CONFIRM! 📦",
        "color": 0x00FF88,
        "description": "**Boss! Customer ne Watch ka order confirm kar diya hai!**\nNeeche diye gaye address par ghari parcel karwayein:",
        "fields": [
            {"name": "👤 Customer Name", "value": "Muhammad Usman", "inline": True},
            {"name": "📱 Customer WhatsApp", "value": "`0301-4455667`", "inline": True},
            {"name": "⌚ Ordered Watch", "value": f"**{item['name']}**", "inline": False},
            {"name": "💵 Total Bill to Collect (COD)", "value": f"**{item['price']} + Rs. 200 Delivery**", "inline": True},
            {"name": "🏠 Delivery Address", "value": f"House 18-A, Street 4, Near Commercial Market, {city}, Pakistan.", "inline": False},
            {"name": "🚚 Dispatch Action", "value": "Ghari local wholesale shop se pack karein ya Trax/Leopard rider ko parcel hand-over karein. Delivery ke baad cash seedha aapko milega!", "inline": False}
        ],
        "footer": {"text": "UMMEHIBA LUXURY WATCHES • COD Dispatch Desk"}
    }
    send_discord(order_alert)

if __name__ == "__main__":
    action = sys.argv[1] if len(sys.argv) > 1 else "ads"
    if action == "order_test":
        test_order_alert()
    else:
        generate_daily_ads()
