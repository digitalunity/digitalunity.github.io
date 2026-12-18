# CVI commercial checkout configuration

Authority: DUE page 187957322 version 3, and the subsequent product-owner instruction to use hosted GoCardless subscription pages directly. ENG-338 owns provider configuration. Website does not implement payments, registration, licensing or provisioning.

## Activate the eight reusable subscription template links

Edit only `assets/cvi-checkout-links.json` after ENG-338 supplies and verifies the URLs.

| Key | Monthly (GBP ex VAT) | Annual (GBP ex VAT) | Assets |
| --- | ---: | ---: | ---: |
| starter | 49 | 490 | 5 |
| professional | 149 | 1490 | 25 |
| business | 299 | 2990 | 100 |
| founding | 99 | 990 | 25 |

Use distinct reusable production subscription template links from the Digital Unity account, not single-use billing request flows or sandbox links. Verify merchant identity, currency, amount including applicable tax, recurring frequency, annual upfront billing, applicable terms, customer data capture, confirmation, and merchant notifications before publication. Founding links must only be active while the first-ten eligibility and 24-month protection can be enforced; remove both links when the offer closes. Null means deliberately disabled. No browser-provided URL, arbitrary redirect, credentials, access token, or API key belongs in this file.

The browser checks HTTPS and the exact production hosted payment hostname and rejects duplicate URLs across offers; this does not establish that a link actually represents the correct merchant, offer or amount. Test each hosted page independently without authorising real payment. After publishing, verify both billing modes, every intended route, browser checkout event and provider notification using an approved test method. Do not claim end-to-end payment or onboarding verification until that evidence exists.

Manual onboarding follows verified provider notifications. Verify mandate and collection status, eligibility, terms and customer-specific fulfilment before issuing a licence and installation instructions. Enterprise remains contact-based; hosted CVI alone is interest-based.

No changes to public purchase logic are needed to add the eight URLs. Disable a link by setting it back to null. No payment data or customer PII is submitted through this website. Existing GA4 convention is retained; begin_checkout records plan/billing only on active checkout click, not payment success.
