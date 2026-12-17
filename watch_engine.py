#!/usr/bin/env python3
"""Generate a truthful daily marketing pack from the approved public catalog."""
import json
import logging
import os
import random
import urllib.parse
import urllib.request

CATALOG_FILE = "catalog.json"
WHATSAPP_PHONE_NUMBER = os.getenv("WHATSAPP_PHONE_NUMBER", "").strip()
logger = logging.getLogger(__name__)
STORE_URL = os.getenv("BASE_URL", "https://ummehiba-watches-pk.vercel.app").rstrip("/")
DISCORD_WEBHOOK = (
    os.getenv("DISCORD_BOSS_WEBHOOK", "").strip()
    or os.getenv("BOSS_DISCORD", "").strip()
    or os.getenv("DISCORD_WEBHOOK", "").strip()
)

def load_products():
    with open(CATALOG_FILE, encoding="utf-8") as f:
        products = json.load(f)
    if not isinstance(products, list) or not products:
        raise ValueError("catalog.json must contain products")
    for product in products:
        for key in ("name", "sku", "slug", "price", "original_price"):
            if key not in product:
                raise ValueError(f"Missing {key} in catalog product")
        if not isinstance(product["price"], int) or not isinstance(product["original_price"], int):
            raise ValueError("Catalog prices must be integers")
    return products

def make_order_link(product):
    if not WHATSAPP_PHONE_NUMBER.isdigit():
        return ""
    message = (
        "Assalam o Alaikum! I am interested in "
        f"{product['name']} (SKU: {product['sku']}) at Rs. {product['price']:,}. "
        "Please confirm availability and delivery details."
    )
    return f"https://wa.me/{WHATSAPP_PHONE_NUMBER}?text={urllib.parse.quote(message)}"


def build_marketing_pack(product):
    discount = product["original_price"] - product["price"]
    percent = round(discount * 100 / product["original_price"]) if product["original_price"] else 0
    order_url = make_order_link(product)
    post_lines = [
        product["name"],
        f"Offer price: Rs. {product['price']:,} (was Rs. {product['original_price']:,} — {percent}% off).",
        STORE_URL,
    ]
    if order_url:
        post_lines.insert(2, "Message us on WhatsApp to confirm the exact model, availability and delivery details.")
        post_lines.append(order_url)
    post = "\n".join(post_lines)
    return post, order_url, percent

def send_discord(content):
    if not DISCORD_WEBHOOK:
        print("[INFO] Discord webhook not configured; skipping notification.")
        return False
    if not DISCORD_WEBHOOK.startswith("https://"):
        print("[WARN] Discord webhook URL is invalid; skipping notification.")
        return False
    payload = json.dumps({"content": content[:1900]}).encode("utf-8")
    request = urllib.request.Request(
        DISCORD_WEBHOOK, data=payload,
        headers={"Content-Type": "application/json", "User-Agent": "UmmehibaStore/1.0"}
    )
    try:
        with urllib.request.urlopen(request, timeout=12) as response:
            print(f"[OK] Discord notification sent (HTTP {response.status}).")
            return 200 <= response.status < 300
    except Exception as exc:
        print(f"[WARN] Discord notification failed: {type(exc).__name__}.")
        return False

def main():
    if WHATSAPP_PHONE_NUMBER.isdigit():
        masked = f"{WHATSAPP_PHONE_NUMBER[:4]}****{WHATSAPP_PHONE_NUMBER[-3:]}"
    else:
        masked = "not configured"
    logger.info("WhatsApp configuration status: %s", masked)

    product = random.choice(load_products())
    post, order_url, percent = build_marketing_pack(product)
    print("=== READY-TO-REVIEW SOCIAL POST ===")
    print(post)
    if order_url:
        print("\n=== WHATSAPP ORDER LINK ===")
        print(order_url)
    else:
        print("\n[INFO] WhatsApp ordering is disabled; phone number is not configured.")
    print("\n[NOTE] Availability and delivery must be confirmed before accepting an order.")
    send_discord(
        "**Ummehiba Luxury Watches — Daily Marketing Draft**\n"
        f"Product: {product['name']}\n"
        f"Offer: Rs. {product['price']:,} (original Rs. {product['original_price']:,}; {percent}% off)\n"
        f"Website: {STORE_URL}\n"
        f"WhatsApp configuration: {masked}\n\n"
        "Draft only: review product photo, stock and delivery details before publishing."
    )

if __name__ == "__main__":
    main()
