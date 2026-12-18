# Search and AI discovery

Public product and pricing information is canonical HTML. JSON-LD describes Digital Unity, website, software, recurring offers, article, breadcrumbs and visible FAQs. No ratings, reviews, certification, guaranteed outcomes, unsupported product coverage or invented availability claims. Enterprise capacity and pricing remain bespoke. Google rich-result eligibility is not asserted. The FAQ is provided for readers; general commercial FAQ rich results are not guaranteed. Open Graph and Twitter title/description metadata are present on eight key pages; Lens uses its existing architecture image. Other key pages use a shared branded 1200×630 PNG social preview. llms.txt is an experimental directory, not a crawler requirement or indexing guarantee.

robots.txt explicitly allows OAI-SearchBot and ChatGPT-User, retaining the prior wildcard policy. Sitemap lists 18 canonical public pages; updated page lastmod dates reflect the actual change. Do not add redirect aliases to the sitemap. Keep factual public copy aligned with pricing and product qualification. Do not include customer information.

IndexNow ownership file: /7a9e2b0c6d48f103e5a1b7c92f04d86e.txt (public verification token; not a credential). The GitHub workflow submits newly changed canonical content after it matches the deployed site, fails safely on publication or API errors, and accepts HTTP 200 or 202 as submission evidence only. The first launch submits all canonical pages; later runs submit only changed pages (including pricing when checkout config changes). Manual: python3 scripts/submit-indexnow.py --all --dry-run; after checking deployment, python3 scripts/submit-indexnow.py --all. For later releases use --since PREVIOUS_DEPLOYED_SHA. No new hosting or paid SEO services required. If the Pages publication differs byte-for-byte from the repository, investigate before changing the check. Review Actions logs for actual delivery. Google does not use IndexNow as a substitute for Search Console.

Account-side actions (require authenticated owner access):
- Google Search Console: select verified Digital Unity property, submit sitemap.xml, inspect the live homepage, Hexjack family, CVI, pricing and article; request indexing where available.
- Bing Webmaster Tools: add/import and verify Digital Unity, submit sitemap.xml, check IndexNow receipt and URL inspection.
- Monitor impressions, search queries, referral traffic and checkout intent without conflating crawl eligibility, indexing and ranking.
- Share the factual article and product pages through approved business channels and relevant independent references; no purchased links, fabricated reviews or unapproved customer references.

Official guidance: https://developers.openai.com/api/docs/bots ; https://www.indexnow.org/documentation ; https://developers.google.com/search/docs/appearance/structured-data/software-app ; https://www.bing.com/webmasters/help/URL-Submission-62f2860b
