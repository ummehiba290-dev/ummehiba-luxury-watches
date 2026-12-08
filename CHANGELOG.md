# Changelog

## 2026-12-08
- Standardized the approved four-product catalog to the 12% promotional prices.
- Updated the marketing engine to read product names and prices from catalog.json.
- Removed unsupported shipping, warranty, open-parcel, free-gift and profit claims from generated marketing copy.
- Changed the SEO helper output to a review-only draft; it no longer auto-publishes pages or claims they are indexed.
- Discord alerts now identify marketing content as a draft and safely skip when no webhook is configured.
- Product availability remains subject to WhatsApp confirmation; stock is not represented as confirmed.

## Operational notes
- Run `python traffic_engine.py --mode build` to generate product pages, robots.txt and sitemap.xml.
- Run `python traffic_engine.py --mode verify` to check the public homepage and product pages and send an optional Discord alert.
- Set a Discord webhook as a GitHub Actions secret named `DISCORD_BOSS_WEBHOOK` (or one of the supported legacy names). Never commit webhook URLs.
- Review product photos, stock and delivery terms before publishing marketing material.
