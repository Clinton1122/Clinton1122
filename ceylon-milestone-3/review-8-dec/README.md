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
