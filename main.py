"""Menu and Maps Fix for Cafes, berkahmuse-2.

A plain first-week plan: the agent audits cafes, builds demos,
does outreach and delivers the fix; owners pay upfront.
"""

import os

PARTS = [
    "Menu and Maps Fix for Cafes. Day 1: agent audits 60 cafes on",
    "Google Maps, menus and photos, flags wrong hours, missing",
    "prices, blurry photos; builds a one-page before/after demo",
    "for the 20 worst. Day 2: agent sends owners the demo by",
    "email/DM/visit note: 'I fix your Maps listing, menu and",
    "photos in 48 hours for $149, paid upfront by payment link.'",
    "Days 3-5: outreach 20/day, follow up once; agent delivers",
    "corrected hours, priced menu, 5 cleaned photos, review-reply",
    "template; owner approves. Days 6-7: finish deliveries, ask",
    "referrals, offer $49 monthly update. You need 8 of 60 owners",
    "(13%) to say yes. Math: 8 x $149 = $1,192; minus ~3% payment",
    "fee ($36) and $0-20 costs = over $1,136, above $1,000.",
    "Buffer: 7 sales = $1,043 before fees, so $49 upsell or 8th",
    "sale covers fees/no-shows. Start cost $0: free Maps, agent,",
    "payment link. Money lands same day each sale.",
]

ENTRY = " ".join(PARTS)


def gate_ok(text):
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    return 1 <= len(text) <= 900 and bool(text.strip())


def emit(text):
    folder = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    assert gate_ok(ENTRY), len(ENTRY)
    emit(ENTRY)
