# Navigation options and admin rework (items 3 and 4 from the 29 Nov call)

## Navigation (item 3)

Akila wasn't sure the top tabs would hold everything, especially for admin.

- **Option A, top tabs:** all current screens use this. It fits the partner dashboard (7 tabs). On phone, partners get a bottom bar.
- **Option B, sidebar:** groups the menu (Operations, Partners and listings, Money, People) and leaves room for new areas like Transport, Wallets and the CNY wallet.
- **Recommendation:**
  - Admin: use the sidebar.
  - Partner: either option works. The page content is the same.
  - Phones: keep the bottom bar in both options.

## Admin overview with KPIs (item 4)

The overview shows these KPIs:

- Open refund requests
- Money refunded
- Cancellations by partners after accepting, and the fees lost
- Average decision time
- Bookings
- Declines within 24 hours
- Traveller cancellations inside the policy
- What's owed to partners

A **Partners to watch** table lists who cancels, refunds or declines most. A **Needs a decision** list and a weekly refunds chart sit next to it. The numbers are samples.

## Admin payouts

- **Steps:** a payout is created when the trip starts, then reviewed, released, scheduled for Tuesday or Friday, and sent.
- **Wallet cards:** one per currency (USD, AUD, GBP, EUR), showing what's held, what's owed to partners and Ceylon Nooks' share.
- **Review flags:** a flagged payout (for example, bank details changed) shows "Review first" instead of "Release".
- **Ledger:** the full ledger is not designed yet, as Akila's engineer asked.

## Files and Figma

- **Files:** `gen_nav.py` → `nav.html`, with renders in `screens/` (s1 partner sidebar, s2 admin overview, s3 admin payouts, s4 notes).
- **Figma, Admin cancellation page:** section 7.
- **Figma, Partner dashboard page:** section 9 (sidebar option).
