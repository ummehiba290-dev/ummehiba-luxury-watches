"""
UMMEHIBA LUXURY WATCHES - Pakistan High-Velocity Traffic & Sales Engine
Produces Viral Marketplace Ads linking directly to Vercel VIP Store & WhatsApp.
"""

import os
import sys
import random
import requests

BOSS_WEBHOOK = os.getenv("BOSS_DISCORD", "")
WHATSAPP_NUMBER = "923308466519"
VERCEL_STORE_URL = "https://ummehiba-watches-pk.vercel.app"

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
        "name": "🏎️ Naviforce Master Dual-Time (Gents)",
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

def generate_daily_traffic_ads():
    print("[*] Generating High-Traffic Pakistan Ads...")
    item = random.choice(WATCH_PRODUCTS)

    direct_order_link = f"https://wa.me/{WHATSAPP_NUMBER}?text=Assalam-o-Alaikum!_Mujhay_{requests.utils.quote(item['name'])}_Cash_On_Delivery_Chahiye"

    fb_ad = f"""🔥 **MEGA SALE: 50% OFF + FREE GIFT BOX!** 🇵🇰
✨ **{item['name']}**

💎 Shandar Royal Look, Scratch-Proof Hardlex Glass!
✅ 100% Water Resistant
✅ Free Luxury Gift Box Included
✅ **Pehle Parcel Khol Kar Check Karein, Phir Payment Dein!**

💰 **Discount Price: {item['price']}** (Original: ~~{item['old_price']}~~)
🚚 Cash on Delivery poore Pakistan mein mojood hai!

👉 **Official Website Par Stock Dekhein:**
{VERCEL_STORE_URL}

👉 **Direct WhatsApp Order:**
{direct_order_link}"""

    marketplace_template = f"""📌 Title: {item['name']} - Box Pack (Cash on Delivery)
💵 Price: {item['price']}
📍 Location: {item['cities'].split(',')[0]} (Free Delivery)
📝 Details: Brand new luxury watch with free gift box. 2 days delivery all over Pakistan. 
Website: {VERCEL_STORE_URL}
WhatsApp: 0330-8466519"""

    embed = {
        "title": f"📢 DAILY HIGH-TRAFFIC MARKETING PACK | {item['name']}",
        "color": 0xD4AF37,
        "description": f"Target Cities: **{item['cities']}**\nNeeche diye gaye ad ko use karke apni website par traffic layein:",
        "fields": [
            {"name": "🌐 Aapki Live VIP Website", "value": f"[👉 **Click to View Store**]({VERCEL_STORE_URL})", "inline": False},
            {"name": "📢 Ready-To-Post Ad Copy (FB / Instagram / Status)", "value": f"```{fb_ad}```", "inline": False},
            {"name": "🏷️ Marketplace / OLX Template", "value": f"```{marketplace_template}```", "inline": False},
            {"name": "💰 Estimated Profit Per Piece", "value": f"**{item['profit']} NET PROFIT**", "inline": True},
            {"name": "📲 1-Tap Customer Order Link", "value": f"[Test WhatsApp Order]({direct_order_link})", "inline": True}
        ],
        "footer": {"text": "UMMEHIBA LUXURY WATCHES • Sales & Traffic Engine"}
    }
    send_discord(embed)

if __name__ == "__main__":
    generate_daily_traffic_ads()
