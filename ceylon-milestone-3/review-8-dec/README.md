# Payouts, 8 December

Akila asked to revisit payouts: payout settings and failed payouts were missing, and there was no way to review what each payout includes. He chose A6.2 (the wallets table), because travellers will pay in 7 currencies.

I looked at the live admin Payouts page and at payout CN-P26-00014 under Failed. I only viewed them: nothing was released, held, retried or saved. The findings are on A6.0.

- **A6.2**: 7 currency wallets (USD, EUR, GBP, AUD, CAD, CNY, JPY). Each status card shows one LKR figure. Tabs: Ready, On hold, Scheduled, Processing, Failed, Paid, Settings. Every payout can be opened.
- **A6.3**: the payout detail, using CN-P26-00014. Each currency transfer has its own status, rate and LKR amount; transfers that worked keep going. Bookings are grouped by the currency the traveller paid in, with price (including add-ons), VAT, commission, VAT handling, refunds and net. Each group is checked against its transfer. The history says who, when and why.
- **A6.4**: failed payouts grouped by reason. Each says in plain words what happened and what to do; the system message sits under "Technical detail".
- **A6.5**: payout settings:
  - schedule: run days, run time, when a booking can be paid out, the smallest payout
  - auto-approve and its limit
  - the "always hold for review" rules
  - what happens when a transfer fails: retry, tell finance, tell the partner, keep sending the transfers that worked
  - transfer purpose, who pays the fees, the remittance email
  - a log of changes
- **A6.1** stays on the page as the earlier option.

The currency list assumes the seventh currency is CAD, as seen on the live site. The live site also has LKR payments, which need no conversion.

## Changes to review (replaces the Policies queue, A4)

Akila explained that a policy is always part of a listing; it is never submitted on its own. Any change to an approved listing or profile goes back to review, and the live version stays valid until then. Today the admin can't see what changed.

- **A4.1**: one queue, "Changes to review", for new listings, listing edits and profile edits. Each item has tags for the sections that changed. High-risk changes, such as bank details, are red.
- **A4.2**: a listing edit opens on the changed sections only. Each shows the live and proposed versions side by side, with checks: the price difference, added and removed photos, and the policy tiers, which is the old A4.1 view. Unchanged sections are folded away, with "Show the full listing". Each section can be approved or sent back on its own.
- **A4.3**: a profile edit with changed bank details. It is flagged as high risk, payouts are held, and the admin is asked to confirm the change with the partner on their old number.
- **A4.0**: notes, including the question for Akila: approve section by section, or make one decision per edit?

## Admin booking page: booking status (9 Dec)

Akila confirmed that reusing the partner booking components works for him. Admin doesn't answer booking requests; it needs to see whether a booking was accepted, and if it was declined or cancelled, who did it and whether it happened automatically.

- **A8.1** now opens with a status card: "Accepted by the partner", with who did it, how long it took, and a step line (requested, accepted, charged, trip). The header pill shows the same status.
- **A8.2** shows every status, each saying who and how:
  - waiting for the partner, with the time left
  - accepted by the partner, manually
  - accepted automatically (instant booking)
  - declined by the partner, manually, with the reason
  - expired, not answered in time: closed automatically
  - cancelled by the partner after accepting: requested by the partner, approved by an admin
  - cancelled by the traveller
  - cancelled by an admin
- The same status is meant to be a column in the admin booking list.

## Admin bookings list (9 Dec)

**A8.0** is the admin bookings list.

- **Status column:** each booking shows its status with who did it and how underneath, for example "Accepted · Arkam · manually · 17 min", "Expired, not answered · System · not answered in 24 h", or "Cancelled by the partner · Arkam asked · Priya approved".
- **Status chips:** All, Waiting for the partner, Accepted, Declined, Expired and Cancelled, each with a count.
- **Search and filters:** search covers the traveller, booking reference and partner. The filters are trip date, partner, type, paid-in currency and "Who" (partner, traveller, admin or system).
- **Amounts:** in the currency the traveller paid, with the approximate LKR underneath, plus the payment state. Flags show unanswered messages, refunds, a hit to the partner's response rate, and cancellations that count towards the 3%.
- **Pages:** 10 per page here, with numbered pages. Each row opens A8.1.

## Admin bookings list on phones (10 Dec)

Akila asked how the list works on phones without sideways scrolling. **A8.3–A8.7** answer that.

- **Rows become cards (A8.3, 390 wide):** each card shows the traveller and reference with the amount and approximate LKR, then the status pill with who did it and how, then the listing and partner, then the trip date, payment state and any flag. Tapping a card opens A8.1.
- **Checked at 320 wide (A8.4):** nothing is cut off; long names and listings wrap instead.
- **Status chips become one dropdown** ("All bookings · 1,284"), next to a **Filters** button.
- **Filters open in a bottom sheet (A8.5):** status, who did it, trip date, partner, type and paid-in currency, with Reset and "Show 1,284 bookings".
- **Applied filters show as chips that wrap (A8.6),** each with a remove button.
- **Pages become "Show 10 more".**
- Text uses the whole-pixel type scale from Akila's 9 Dec guideline. The main button uses #D4431A so its white text passes contrast.
- The same card pattern can be used for the other admin tables (payouts, partners, changes to review).

## Akila's answers (9 Dec), applied

- **Pay later:** there is no deposit. A booking is either paid in full or with buy now, pay later. The checkout already works this way; his sample deposit receipt (R5) doesn't apply.
- **Currencies:** USD, GBP, EUR, CAD, AUD, JPY and CNY. LKR is not a payment currency. In A6.3 and A6.4 the seventh transfer is now CNY, and A6.0 notes that the live LKR transfer is test data or a bug.
- **Changes to review:** one decision per edit, as the current code does. The per-section buttons are gone from A4.2 and A4.3; the note to the partner says which sections to fix.
- **Commission invoice (P8.10):** "VAT on our fees: not charged at the moment" replaces the placeholder. If VAT starts, it will be charged on the commission and the VAT processing fee.
