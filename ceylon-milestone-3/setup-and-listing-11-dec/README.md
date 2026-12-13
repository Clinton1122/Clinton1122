# Business setup and listing submission (11 Dec)

Akila asked for these before the next batch so he can plan development of the partner onboarding and listing dashboards. Both follow the live flows on app2, so fields and step order stay close to what's built.

## Business setup (Figma section J, J5–J15)

The 5 steps before "Submit for review". J1–J4 (9 Dec) cover what happens after.

- **J6 Welcome:** individual or company, what you'll offer, and what to have ready.
- **J7 Basic information** (private), with a "who sees this" panel.
- **J8 Business details** (public), with a live profile preview.
- **J9 Documents, company:** BR, SLTDA (Yes or Not yet, with expiry date), VAT and TIN, insurance.
- **J10 ID, individual:** name as on the ID, NIC or passport, and a photo that can't be read.
- **J11 Payout details** (optional), **J12 Review and submit** (leads to J1).
- **J13 What's missing:** the state after pressing Continue with gaps.
- **J14, J15 Phone.**

Changes from live:
- Progress counts steps done; live shows 75% on the last step.
- "Not yet" for SLTDA works. Live fails with "Could not save profile" because `sltda_registration_number` can't be null in `tour_agency_profiles` (backend fix needed).
- Minimums shown while typing, one summary of what's missing, SWIFT filled in from the bank, account number typed twice, account name must match the BR or ID, expiry reminders, "Saved just now" in the header.

## Listing submission (Figma section L, L0–L10)

We filled in every step of "Add Experience" with our own test draft on 11 Dec and stopped before Submit. Live captures are in `live/`.

- **L1 Basics:** title, type, description, highlights, search words, start and meeting point, photos.
- **L2 Itinerary and price:** private or group, format, start and length, who can join, price with "Travellers pay" and "You receive".
- **L3 What's included:** how guests join, inclusions, fitness, insurance, FAQs.
- **L4 Policies and booking:** instant or accept each one, booking cutoff, cancellation presets or custom tiers (the P7.2 component), add-ons, terms.
- **L5 Review and submit**, **L6 With our team**, **L7 Needs changes**, **L8 Live**.
- **L9, L10 Phone.**

Changes from live:
- Live says "Minimum 5 photos recommended", then blocks with "Upload at least 5 files". The 400-character description minimum only shows as an error. Both are now shown up front.
- Currency sits next to the price (live puts it in step 4).
- Step 4 is renamed "Policies and booking". Booking cutoff and the cancellation policy (Flexible, Moderate, Strict, Non-refundable, Custom tiers) are the approved P7.2 components, unchanged (corrected 13 Dec in Figma; `src/gen_lst.py` still has the older version, Figma is the reference).
- A review step before submitting; live submits straight from step 4.
- The paid "Highlight this listing" offer moves to after the listing is live.

## Questions for Akila

- Payout days: Monday and Thursday (onboarding) or Tuesday and Friday (admin payouts)?
- Should partners still price in LKR, given travellers can't pay in LKR?
- Can a submitted listing be edited while it's in review, and which edits to a live listing need review?
- Review times assumed: 2 business days for profiles, 1 for listings.
- New role, team size and date of birth fields: keep or drop?
