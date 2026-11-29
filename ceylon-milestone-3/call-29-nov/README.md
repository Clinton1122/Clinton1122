# Changes after the 29 Nov call with Akila (items 1 and 2)

Source of truth: the call transcript (Gemini notes, 29 Nov 2026). Items 1 and 2 of the agreed list: partner refunds and partner bookings.

## What changed and where it is in Figma

| Change | Why (from the call) | Figma |
|---|---|---|
| Refunds has three tabs: Needs your reply, In progress, Closed | Akila couldn't find settled refunds (10:35, 41:16) | Partner cancellation, section 0 |
| In progress is split into "Waiting for the traveller" and "With our team" | "Waiting on someone else" was unclear; if it's with admin, say so (07:26–10:35) | Partner cancellation, section 0 |
| Closed tab: outcome, money back to traveller, effect on payouts, which payout | Partners see all past refunds in one place | Partner cancellation, section 0 |
| Reply panel starts with "Talk to Daniel first" | Chat and agree before offering, less back and forth (14:47) | Partner cancellation, section 0 |
| Traveller refund request: "Ask here, not through your bank" | Avoid chargebacks (14:47–16:16) | Traveller cancellation, section 6 |
| New booking requests with Accept and Decline, 24-hour countdown, on Bookings and Today | Partners accept within 24 h; declining doesn't affect ranking (17:40–19:30) | Partner dashboard, sections 1 and 2 |
| Decline asks for a reason and can suggest another date | Same | Partner dashboard, section 2 |
| Booking page: visible "Can't run this booking? Cancel booking" link | Akila couldn't find the partner cancellation (19:30) | Partner dashboard, section 2 |
| Cancel form: "Cancelling after you accept affects your ranking"; invented 3-cancellations rule removed | Penalty not decided (19:30) | Partner dashboard, section 3 |
| Checkout: "charged once your host accepts" | Travellers aren't charged until the partner accepts (17:40) | Traveller cancellation, section 6 |

## Working answers, marked "To confirm with Akila"

1. Payouts on Mondays, once the trip has started. The Refunds history uses Monday payouts. The Money pages and Today's "Next payout" still show Monday and Thursday; they change in item 5 (Earnings and payouts).
2. Partners paid in LKR (unchanged for now).
3. Checkout wording "charged once your host accepts".
4. Bank-dispute wording for travellers.
5. Any penalty for cancelling after accepting.

## Files

`gen_v3.py` → `v3.html` (new screens, rendered with the plan folder's `build4.js v3`); `screens/` holds the PNGs. The updated Today, Bookings, booking page and cancel form come from `../partner-dashboard/gen_dash.py`.

## Partner booking page, rebuilt (30 Nov, Akila's notes)

Akila asked for the booking summary at the top of the partner's booking page to be useful to service providers, using what travellers enter at checkout (pickup, notes for the host). The page now uses his earnings layout.

- **Trip details:** when (date, start time, length, sunrise, add to calendar), pickup (time and place, open in Maps), guests by name, and contact (phone or WhatsApp, country, language, message).
- **Pickup change alert** when the traveller has asked for a different pickup.
- **From the traveller, at checkout:** the "Anything the host should know?" note.
- **Booking:** reference, booked date and time, how they paid, add-ons.
- **Your team:** assigned guide and vehicle (changeable) and private notes.
- **Earnings (his layout):** every line in LKR first, with USD and the traveller's currency (EUR) underneath. Lines: price, VAT, gross, commission, VAT handling fee, you receive. The service fee is mentioned underneath; it isn't taken from earnings.
- **You'll receive:** LKR, with USD and EUR, plus expected payout (Tuesday or Friday after the trip starts), payment status and invoice download.
- **How we convert your payout:** the traveller's currency converts straight to LKR; the LKR figure is an estimate until the payout is released.

Akila's answers recorded: payouts go out on Tuesday and Friday for bookings that have started; partners are paid from each currency wallet but receive LKR; LKR is the main currency in the partner dashboard. Pay later shows only the exact charge date (no "5 days before").

Files: `gen_bk.py` → `bk.html`; `screens/booking-page-*.png`. In Figma: Partner dashboard, section 2.
