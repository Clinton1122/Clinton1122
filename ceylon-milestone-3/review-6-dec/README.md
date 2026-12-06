# Akila's 6 December comments: what changed

Source: Akila's 11 comments on the Figma page, the sample documents in his Drive folder (R1–R7), and the WhatsApp chat of 6 Dec. The PDFs themselves aren't in the repo.

Everything is on the Figma page **Milestone 3 · All designs (start here)** and in the clickable prototype (version 7). Screens are in `screens/`; generators and HTML are in `src/`.

| # | Screen | Akila asked | What changed |
|---|---|---|---|
| 01 | P2.1 Bookings | Calendar isn't needed for experiences now. It's needed for transport. | The List / Calendar switch is gone. A "Jump to a date" button takes its place. The calendar gets designed with the transport flow, around vehicles and drivers. |
| 02 | A2.1 and the other admin screens | Swap the admin top tabs for the sidebar. | A2.1, A3.1, A3.2, A4.1 and A5.1 now use the same admin sidebar as A1 and A6 (Operations, Partners and listings, Money, People), with the same badges. No admin desktop screen has top tabs now. |
| 03 | P8.6 statement, payouts table | Payouts can't be shown in USD. One payout holds several currencies, each converted straight to LKR. | The "Payable, USD" and "Rate" columns are gone. Each payout is one line with its LKR total, the currencies travellers paid in, and the bank reference for each currency transfer. A note says to open the payout to see each conversion. |
| 04 | P8.6 statement, bookings table | Same logic. | The bookings table is in LKR, with a "Paid in" tag (GBP, EUR, USD, AUD) on each booking. Totals add up to what reached the bank. |
| 05 | P8.6 statement and the other documents | Match the multi-currency payouts, show LKR, and make VAT responsibility clear on every relevant document. | New **page 1** (P8.6): account summary in LKR and a VAT box ("You must declare this VAT and pay it to the IRD"), then the payouts. **Page 2**: bookings and refunds in LKR, then the month's VAT worked out (collected, less refunded, to declare). New **payout remittance** (P8.9): one transfer per currency with its conversion, plus the same VAT box. New **commission invoice** (P8.10): our fees only in LKR, with a box saying the VAT on bookings isn't on it and is the partner's to pay. Layout follows Akila's samples R1–R3. |
| 06 | P8.7 upcoming payouts | Approved. | No change. |
| 07 | P7.1 Listings | Approved. | No change. |
| 08 | P6.1 Messages | Make it obvious who wrote each message, and show read receipts like the live chat. | The partner's messages are on the right, the traveller's on the left with their initials. Names show at the start of each run. Under the partner's messages: "Delivered", then "Read" with the time. |
| 09 | Admin booking page | Use the partner's booking page and add the admin information, so developers reuse the same code. | New **A8.1**: the P2.5 layout inside the admin sidebar. It adds admin-only panels: the full money split (what Emma paid, what the partner receives, what Ceylon Nooks keeps after card processing), partner and traveller records, payment reference, an activity log, and admin actions. Contact details are always visible to admin. |
| 10 | P2.1 Bookings | Same page or a new page as the list grows? | Same page. Upcoming shows the next 7 days, grouped by day. The end of the list has "Show the next 7 days" and "Jump to a date". Past and Cancelled use pages of 25. Search covers anything further away. |
| 11 | P8.3 Statements | Same question. | One year at a time, with a year switcher. Twelve statements at most per year, so there are no pages. The year summary card follows the selected year. |

## WhatsApp: price lines for each pricing type

New frame **T0.2**. Akila's guess is right, with two additions:
- Group prices name their limit, for example "Private group, up to 6".
- Free age bands still show, as "Free".

It shows four cases:
- per person, adults only
- per person with age prices: "2 adults × US$100.00", "3 children, 4 to 11 × US$87.00", "1 infant, under 4 · Free"
- private group at one price
- private group with extra guests

Every line follows one rule: what, how many, × price each, then the amount.

## Akila also said

- He prefers the sidebar ("cleaner and easier to navigate"). That's done for both dashboards.
- He shared access to the admin and partner dashboards on app2.

## Questions for Akila

1. **Pay later (R5).** The sample deposit receipt takes a 30% deposit today. Our checkout checks the card today and charges nothing until the pay-later date. Which model is it? The checkout copy and the receipt need to match.
2. **Refund admin fee (R7).** The sample refund note uses a flat USD 6.00 admin fee. A2.1 uses a 5% processing fee, which can be waived. Which one is final? The refund emails follow it.
3. **Tax on our fees.** The commission invoice keeps Akila's placeholder line until the accountant confirms how tax on Ceylon Nooks' fees is handled.
4. **Live admin booking drawer.** A screenshot of the current drawer would let us check that A8.1 keeps everything it shows today.

## Still waiting

- Two email addresses for the test partner accounts (individual and company). We need them to redesign the joining process and the approval-waiting view.
