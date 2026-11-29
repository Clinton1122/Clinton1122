# Partner money: Tuesday/Friday payouts, LKR first (30 Nov, Akila's answers)

Rules from Akila:
- Payouts go out every **Tuesday and Friday**, for bookings whose trip has **started**.
- Partners are paid from each currency wallet (AUD, USD, LKR, GBP, EUR, CNY coming) but receive **LKR** in their Sri Lankan account. Each currency is a separate transfer with its own reference on the bank statement.
- **LKR is the main currency** across the partner dashboard. It's an estimate (rate at the time of booking) until the payout is released.
- Only the booking page shows the currency the traveller paid in and the listing currency (USD).
- Don't call it "Ledger". Show partners what they've earned and what's coming.

## What changed

| Screen | Change |
|---|---|
| Money · Payouts and earnings (new) | Overview: paid this month, next payout, money coming up from confirmed bookings by month. Payout list every Tue/Fri. Payout detail: LKR total, "from £… + €… + US$… + A$…", progress (trips started → payout created → sent → in your account), one transfer per currency with rate and bank reference, every booking in the currency paid with LKR, refunds, and bookings held while refunds are decided. Desktop and phone. |
| Today | Next payout Fri 25 Sep, LKR, 4 currencies, estimate. |
| Bookings and booking requests | LKR first, ≈ USD underneath; "Payment is on hold" on requests. |
| Refunds tabs | LKR first; history payout dates on Tue/Fri. |
| Statements | Refunds and year totals in LKR. |
| Bank details | Tue/Fri schedule; one transfer per currency with its own reference. |
| Older boards (refunds more than earnings, monthly statement) | Payout dates moved to Tue/Fri. |

Numbers come from `money_data.py` (rates fixed at booking: 1 USD = LKR 301.25, 1 GBP = 1.27 USD, 1 EUR = 1.17 USD, 1 AUD = 0.66 USD). Commission 10% of price, VAT 18%, VAT handling fee 4.42% of VAT.

In Figma: Partner dashboard, section 6 (and a copy in Partner cancellation, section 6).
