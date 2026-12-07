# Akila's 7 December questions and Finance comments: what changed

All of this is on the Figma page **Milestone 3 · All designs (start here)**. Screens are in `screens/`; generators and HTML are in `src/`.

## Date changes (WhatsApp, 7 Dec)

Akila asked how either side hears about a date change. That step wasn't designed, so it is now.

- **P10.0** is a table of the three ways a date change starts (traveller asks, partner offers in reply to a refund request, partner offers on the booking page). For each one it shows who is told, how, the reply deadline, and what happens if they accept or don't.
- **P10.1** is the first step when the partner offers a date from the booking page: talk to the traveller first, with a reason and a message. "We've already talked" skips to the dates.
- **P10.2**: choose up to 3 dates, a note to the traveller, and the reply deadline. The price stays the same and there's no fee.
- **P10.3**: the banner on the partner's booking page for each state: waiting, accepted, declined, no answer.
- **P10.4**: the partner answering a traveller's request: accept, suggest another date, or can't move it.
- **P10.5**: how the partner hears: email, WhatsApp, and a line in the Messages thread that both sides see.
- **T6.1–T6.3**: the traveller's email, the offer card on their booking, and the accepted state.
- The existing request tracker T5.2 covers an offer made in reply to a refund request.

P5.3 and P5.10 show the same "offer another date" step: P5.3 is the desktop panel and P5.10 is the phone version.

## Checkout payment methods (5 Dec), now in Figma

- **T2.4**: Google Pay is first and chosen on Android or Chrome.
- **T2.5**: Apple Pay is first and chosen on iPhone, iPad or Mac.
- **T2.6**: "Credit or debit card, all major cards accepted", before a number is typed.
- **T2.7–T2.8**: the card brand detected from the number (Diners Club, UnionPay).

## Finance (A1.3)

- **Periods**: This week, the month and Last 90 days stay. "More periods" adds the last 6 and 12 months, this year, last year and a custom range (A1.4). Comparisons always use the same days, for example 1–24 Sep against 1–24 Aug, or are labelled "to date".
- **Currency switch**: USD, AUD or LKR. The amounts are converted for display only.
- **Cards**: they are clickable. The selected card has a border and an "In the chart" label.
- **Money held vs money owed**: the ratio (1.12×) against a target, what is held (wallets and bank) and what is owed (partner payouts, VAT due, refunds approved but not paid, open disputes). It also shows the last reconciled date, unmatched transactions and a link to the ledger.
- **Revenue after costs**: each revenue line, minus payment processing, gives net revenue and the net take rate.
- **Revenue by month**: the take rate is shown under each month.
- **Needs action**: only the items off target, colour-coded: payouts on hold, the oldest refund, and the share of booking value from the top 5 partners. Everything on target is one summary line. The refund rate is no longer repeated.
- **What's coming next**: booking value for the next 30, 60 and 90 days, and payouts due in the next 14 days.
- **VAT payable**: the next IRD filing date and amount, marked "from when we register".
- **Currencies**: what is held in each currency, what was transferred out, the rate used and the FX gain or loss.

## Akila's follow-up on A1.3, A8 and payment methods (8 Dec)

- **A1.3**: the current month's bar is now solid orange. The striped fill didn't come through in Figma.
- **A8.1, admin booking page**:
  - **What Emma booked** lists every line item: the experience plus each add-on. "Base price" is the total of all line items, as on Akila's page. It also shows the payment option (pay now or pay later), the card, the rates at booking (commission, platform fee, VAT) and the listing version.
  - **Money** is shown in the currency the traveller paid in, plus LKR. The approximate USD at booking sits beside the totals, so admin can explain an amount to the partner.
  - **Our costs** shows every line even at 0: payment processing, coupon or guest pass, affiliate payout, partner referral share, and our VAT.
  - **Net margin** shows as a percentage of the base price.
  - **Partner receives** shows the estimate at booking and the settled amount (pending until the payout).
  - An **Internal notes** card has been added.
- **P2.11, partner view with add-ons**: the same line items on the partner's booking page. Lines that don't apply, such as a referral share, are hidden for partners.
- **Payment methods**: approved, no changes.
