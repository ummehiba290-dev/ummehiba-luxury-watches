"""
UMMEHIBA LUXURY WATCHES - Pakistan High-Velocity Traffic & Sales Engine
Produces Viral Marketplace Ads linking directly to Vercel VIP Store & WhatsApp.
"""

import os
import sys
import random
import requests

BOSS_WEBHOOK = os.getenv("DISCORD_BOSS_WEBHOOK", "").strip() or os.getenv("BOSS_DISCORD", "").strip()
WHATSAPP_NUMBER = os.getenv("WHATSAPP_NUMBER", "923308466519").strip()
VERCEL_STORE_URL = "https://ummehiba-watches-pk.vercel.app"

WATCH_PRODUCTS = [
    {
        "name": "👑 Royal Skeleton Automatic (Gents)",
        "price": "Rs. 3,999",
        "old_price": "Rs. 6,999",
        "features": "Skeleton-style dial design, metal link bracelet, analog display",
        "cities": "Karachi, Lahore, Islamabad, Rawalpindi"
    },
    {
        "name": "💎 Starry Sky Diamond Mesh (Ladies)",
        "price": "Rs. 1,999",
        "old_price": "Rs. 3,800",
        "features": "Decorative starry-style dial, magnetic mesh-style strap",
        "cities": "Lahore, Faisalabad, Multan, Karachi"
    },
    {
        "name": "🏎️ Naviforce Master Dual-Time (Gents)",
        "price": "Rs. 2,999",
        "old_price": "Rs. 5,500",
        "features": "Analog and digital dual-time styling, sports-style strap",
        "cities": "Peshawar, Rawalpindi, Sialkot, Karachi"
    },
    {
        "name": "💍 Luxury Royal Couple Set (His & Hers)",
        "price": "Rs. 4,499",
        "old_price": "Rs. 8,500",
        "features": "Matching two-watch set with coordinated two-tone styling",
        "cities": "Islamabad, Lahore, Karachi, Gujranwala"
    }
]

def send_discord(embed):
    if not BOSS_WEBHOOK:
        return
    try:
        requests.post(BOSS_WEBHOOK, json={"embeds": [embed]}, timeout=10)
    except Exception as e:
        print(f"[!] Discord notification failed ({type(e).__name__}).")

def generate_daily_traffic_ads():
    print("[*] Generating High-Traffic Pakistan Ads...")
    item = random.choice(WATCH_PRODUCTS)

    direct_order_link = f"https://wa.me/{WHATSAPP_NUMBER}?text=Assalam-o-Alaikum!_Mujhay_{requests.utils.quote(item['name'])}_Cash_On_Delivery_Chahiye"

    fb_ad = f"""⌚ **Ummehiba Luxury Watches**
✨ **{item['name']}**

{item['features']}

💰 **Listed Price: {item['price']}**
📦 Delivery and payment options are subject to confirmation.

👉 **View product details and current availability:**
{VERCEL_STORE_URL}

👉 **Ask / Order on WhatsApp:**
{direct_order_link}"""

    marketplace_template = f"""📌 Title: {item['name']}
💵 Listed Price: {item['price']}
📍 Target cities: {item['cities']}
📝 Details: Please confirm product specifications, stock, delivery charges and payment options before ordering.
Website: {VERCEL_STORE_URL}
WhatsApp: {WHATSAPP_NUMBER}"""

    embed = {
        "title": f"📢 DAILY HIGH-TRAFFIC MARKETING PACK | {item['name']}",
        "color": 0xD4AF37,
        "description": f"Target Cities: **{item['cities']}**\nNeeche diye gaye ad ko use karke apni website par traffic layein:",
        "fields": [
            {"name": "🌐 Aapki Live VIP Website", "value": f"[👉 **Click to View Store**]({VERCEL_STORE_URL})", "inline": False},
            {"name": "📢 Ready-To-Post Ad Copy (FB / Instagram / Status)", "value": f"```{fb_ad}```", "inline": False},
            {"name": "🏷️ Marketplace / OLX Template", "value": f"```{marketplace_template}```", "inline": False},
            {"name": "📲 1-Tap Customer Order Link", "value": f"[WhatsApp Inquiry]({direct_order_link})", "inline": True}
        ],
        "footer": {"text": "UMMEHIBA LUXURY WATCHES • Sales & Traffic Engine"}
    }
    send_discord(embed)

if __name__ == "__main__":
    generate_daily_traffic_ads()
