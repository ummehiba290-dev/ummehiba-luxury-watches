# Sales Automation Foundation — Ummehiba Luxury Watches

## Goal
Prepare a reliable workflow for product intake, website listing, customer enquiries, and compliant marketing. This document does not promise search rankings or sales volume.

## Product intake
1. Assign each physical watch a unique SKU.
2. Capture front, back, side, and packaging photos. Use the actual model; do not substitute stock photos.
3. Confirm brand/model, movement, materials, water resistance, warranty, stock, price, courier charges, COD availability, and delivery estimate with the supplier.
4. Enter the verified facts in `product_intake_template.csv`.
5. Keep every new product in `DRAFT` until its photos and claims are checked.
6. Only approved products should be added to `catalog.json`. The existing static-site build can then generate product pages from the catalog.

## Automation phases
- **Phase 1 — Catalog accuracy:** replace mismatched/uncertain images with owner-supplied product photos; remove unverified claims; validate stock and price.
- **Phase 2 — Website listing:** build a repeatable intake-to-catalog workflow, unique product pages, canonical URLs, sitemap updates, structured product data, and WhatsApp order links.
- **Phase 3 — Marketing:** generate product-specific captions and creative briefs from approved catalog facts; queue content for review and schedule only through supported, authorized platform integrations.
- **Phase 4 — Order operations:** capture order enquiries, send order alerts, maintain an order log, and provide a manual confirmation step before accepting stock/payment commitments.
- **Phase 5 — Growth measurement:** track search impressions, clicks, product-page visits, WhatsApp enquiries, confirmed orders, cancellations, and fulfilment. Improve based on measured results.

## Important operating limits
- Google ranking and order volume cannot be guaranteed. SEO takes time and depends on competition, site quality, demand, and search-engine decisions.
- Website pages can be generated from the catalog. Publishing listings or posts to Facebook, Instagram, TikTok, Google Merchant Center, or marketplaces requires the relevant approved account/API integration and platform permissions.
- Do not auto-publish unverified prices, stock, discounts, delivery promises, warranty, water resistance, or product images.
- Do not expose supplier costs, margins, customer personal data, API keys, or webhook URLs in public files.
- Keep a human confirmation step for stock, payment, delivery address, and order acceptance until the order workflow is tested.

## Owner inputs needed for each new watch
- Actual product photos (front/back/side/box)
- Brand and exact model number, if any
- Purchase cost (private; never publish)
- Selling price and stock quantity
- Verified specifications and warranty
- Delivery/COD terms and courier charges
- Which channels are approved for listing/marketing

## Current branch scope
This is a planning/intake foundation only. It does not alter the live website, publish marketplace listings, send marketing posts, or merge pending security work.
