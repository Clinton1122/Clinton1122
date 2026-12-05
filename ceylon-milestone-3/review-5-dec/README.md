# Akila's Milestone 3 comments (2–5 Dec), and what changed

The 17 comments come from the comment review PDF. Each row gives the Figma frame code on the page "Milestone 3 · All designs (start here)".

| # | Frame | Comment | What changed |
|---|---|---|---|
| 01 | T1 | Can be finalised | The section is marked FINAL. No design change. |
| 02 | P1.1 and every partner desktop frame | Sidebar on desktop for partner and admin; show what "More" opens on mobile | Every partner desktop screen now uses the left sidebar (Today; Work: Bookings, Refunds, Messages; Your business: Listings, Money, Account), the same pattern as admin. The old "option B" frame is removed. New P1.7 shows the phone More sheet: Listings, Money, Account and bank, Help and partner team, Sign out. |
| 03 | P2.1 | No horizontal scrolling on smaller screens? | New P2.7: on phones and small tablets each booking stacks into a card (time and status, guest and experience, then pickup and price), and Accept and Decline go full width. The text in the "New booking requests" box no longer runs past the edge. |
| 04 | P2.5 | What is the Guest sheet? | New P2.8: a one-page printable sheet for the guide with pickup (including a pending change), team, guests with dietary notes, how to contact the lead guest, and the emergency line. There's one entry point now, the Guest sheet button at the top; the duplicate under Booking actions is gone. |
| 05 | P2.5 | Phone number only shown 24 hours before the experience | The Contact column now says "Phone number shows Fri 25 Sep, 5:30 AM, 24 hours before the trip", with Message Emma as the way to reach her. New P2.9 shows the contact column before and inside the 24 hours. |
| 06 | P2.5 | We don't encourage contact outside the platform | WhatsApp is removed from the partner's contact details. On the traveller side, the confirmation page now says the host confirms pickup in Ceylon Nooks messages, and the phone fields say "for urgent changes on the day" rather than "WhatsApp works best". |
| 07 | P2.5 | Emphasise VAT | The VAT row reads "VAT, you pay this to the IRD" and is no longer green, so it doesn't look like income. A new "About VAT" box under the earnings says how much of the payout is VAT and that the partner pays it to the IRD. |
| 08 | P7.1 | All listing types here? What happens on New listing? | One Listings page for all types: a type filter (Experiences, plus Stays and Transport marked coming soon) and a type tag on each card. New P7.3: New listing opens a type picker first. |
| 09 | P7.1 | Actions by status | Every card has a ⋮ menu (open on the live card in P7.1). New P7.4 shows each status: Live (Pause, Duplicate, Edit, Open live listing), Paused (Re-activate, Duplicate, Edit, Delete), With our team (Open to edit, Duplicate, Delete), Draft (Continue, Delete). |
| 10 | P7.2 | Booking cutoff | New "Booking cutoff" choice on the listing form: 3, 6, 12, 24 (default) or 48 hours, in Sri Lanka time (GMT+5:30). Listings confirmed manually need at least 24 hours. The traveller preview shows "Book at least 24 hours ahead". |
| 11 | P8.1 | Upcoming payouts by month? | Yes. New P8.7: tapping a month in the "Coming up" chart lists that month's Tuesday and Friday payouts, each marked as an estimate, with the bookings expected in the selected one. |
| 12 | P8.1 | Show their VAT obligation | The payout detail has a "VAT in this payout" box. Statements (P8.3) show "VAT to pay the IRD" for every month, the yearly total, and a reminder box. |
| 13 | A1 | Revisit later | The section is marked PARKED. No design change. |
| 14 | A6.1 | More than four wallets? | New A6.2: four or fewer wallets show as cards; five or more switch to a table with a total in LKR (example with CNY and JPY). |
| 15 | D1 | Supposed to be a button? | Fixed. The dark-mode primary button (Reply to Daniel, Message Emma) is orange with a visible label again. |
| 16 | D2 | Don't highlight this | The fee note under earnings now uses the card's muted surface in both themes. |
| 17 | P2.5 (best guess) | Don't display the percentage | The rates are removed from the earnings rows (VAT, Commission, VAT handling fee) and from the listing form's price check. **To confirm with Akila** which percentage he meant. |

Partner amounts that mention the fee now say "platform fee", to match Akila's wording on the traveller side.

**Prototype:**
- Online: https://claude.ai/artifact/BixLJ4R1MHb7ngj4tzjgJU.
- In Figma: Present on the Milestone 3 page. 264 links were rebuilt after the frames were replaced.

## Two more comments (5 Dec)

| # | Where | Comment | What changed |
|---|---|---|---|
| A | A1 | A separate section or screen for platform health and finance? Then A1 can be marked complete. | New **A1.3 Finance**, under Money in the admin sidebar. It shows booking value, Ceylon Nooks revenue by source (commission, platform fee, VAT handling fee, processing fees kept on refunds), VAT collected for partners vs VAT on our own fees, payouts sent, scheduled and failed, health (refund rate, partners over 3%, chargebacks) and revenue by month. It's a summary, not the ledger. The overview's "Refunded" and "Owed to partners" cards link to it. A1 is marked COMPLETE. |
| B | Milestone 2 page, M L 02 | What happens when someone taps chat on the listing page? Does it open in the dashboard? | It opens over the listing, so the chosen date isn't lost. If signed out, the traveller logs in first. A message box then opens with the tour, date and travellers filled in, plus quick topics (pickup, dietary needs, accessibility, private group). After sending, a confirmation shows the message and links to the traveller's Messages, where the reply arrives. The partner answers from Messages in their dashboard (P6.1). Nothing goes off the platform. It's built into the working listing prototype; the Figma frames are M L 08a to 08d on the Milestone 2 page and T0.7 to T0.10 on the Milestone 3 page, linked in Present. |

Screens: `screens/ask-1-link.png` to `ask-4-sent.png`; the Finance screen render is `../admin-rework/screens/nav-s6.png`.

## Checkout and two missed replies (5 Dec)

| # | Where | Comment | What changed |
|---|---|---|---|
| 1 | Checkout, payment method (C 07 and every checkout frame) | Put Google Pay or Apple Pay first, then card, then the rest. The wallet is chosen by device. | The device wallet now comes first and is selected by default: Apple Pay on Apple devices, Google Pay everywhere else, one at a time. Card is second, Alipay last. The card form stays closed until card is chosen. With pay later, the wallet shows the same "checked today, charged on (date)" note. Built into the working checkout (`?wallet=apay` or `?wallet=gpay` to preview). Figma: new section C 12 on the Milestone 2 page; the older checkout frames are labelled "payment block updated in C 12". |
| 2 | Checkout, card logos | Any card is accepted; detect the brand as the traveller types | The card row says "All major cards accepted", with Visa, Mastercard, Amex, UnionPay and "+ more". The card number field shows a generic card icon, then switches to the detected brand: Visa, Mastercard, Amex, UnionPay, Diners Club, JCB or Discover. C 12c and C 12d show both states. |
| 3 | P2.5 | A version for referral bookings | New **P2.10**, using Akila's referral rules: commission at the referral rate, plus the partner's share of the platform fee. A banner reads "You earned an extra LKR 6,326.25 from your referral code… without it, you would have received LKR 90,426.21". Amounts only, no percentages. The traveller's 5% off comes out of the platform fee. |
| 4 | P8.1 | How does Money look on a phone? | New **P8.8**: month chips, two summary cards (next payout, paid this month), VAT to pay the IRD, then one row per payout that opens its detail (P8.2). The phone More menu now opens it. |
