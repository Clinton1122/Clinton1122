# Where everything is in Figma (updated 23 Dec)

Everything for Milestone 3 is on one page: **Milestone 3 · All designs (start here)**. The page has four areas. Web is on the left, phone on the right; light mode on top, dark mode below:

| Area | Where | Contains |
|---|---|---|
| A · Web (desktop) · light mode | top left | 211 frames |
| C · Phone · light mode | top right | 185 frames |
| B · Web (desktop) · dark mode | bottom left | 189 frames (no dark PDFs, emails, notes or the printable guest sheet) |
| D · Phone · dark mode | bottom right | 185 frames |

Each area has one row per user (Traveller, Partner, Admin) with a large label. Inside a row the flow sections sit side by side, named "<flow> · web|phone · light|dark". Above the four areas:

| Group | Contains |
|---|---|
| 0 · Start here | 00 (flow and notes) |
| 7 · Components and tokens | C1 |
| 8 · Planning boards | B1–B3 |
| 9 · Archive: superseded, do not build | A7 (old admin phones), D1–D4 (early dark samples) |

A phone screen has the same code as its web screen. A phone screen's name ends in "· phone", and a dark screen's name ends in "· dark". Details: `all-screens-13-dec/README.md`.

**Prototype:** all four areas are clickable. In Present mode the flow list has one starting point per flow, named "Web · light · …", "Web · dark · …", "Phone · light · …" and "Phone · dark · …" (132 in total). Main buttons go to the next screen, Back, Cancel and Close go back, and sidebar, tab bar and admin menu items open their section. State screens without a button move on with a click anywhere. Links stay inside their own area. The only exceptions: web T6.1 (email) opens the T6.2 phone dashboard, and web dark links to PDFs and the guest sheet open the light versions, because those documents only exist in light.

**14 Dec round** (`round-14-dec/README.md`): new state frames L2.1, L2.2, L3.1, L4.1, L4.2, L10.1 (phone) and T7.0a–c (phone), plus updated J6–J15, L6 and A11.1. Traveller dark mode has two new tokens, canvas and field.

**18 Dec round** (`round-18-dec/README.md`): new state frames L2.3, L2.4, L2.5 (web and phone) and A10.2a, A10.2b (web and phone), plus updated J6, J10, L2, L2.1, L2.2, L10.1 and A10.2. Each in light and dark.

**19 Dec** (`round-19-dec/README.md`): new A4.4, New listing review (web and phone, light and dark).

**20 Dec** (`availability-20-dec/README.md`): new P12, Availability. One calendar per business profile, block dates that open again by themselves (web and phone, light and dark).

**21 Dec** (`transport-partner/README.md`): new P13, Transport listings and the vehicle register, from Akila's My Transport brief (web and phone, light and dark). Then P14, Add transport: type picker, 4 steps for each type, review and the states around them. Then P15, editing an approved listing.

**23 Dec** (`availability-20-dec/README.md`): P12 completed: month view, block chosen listings or vehicles, edit and remove a block, days it runs and bookings a day.

Colour variables (Light and Dark) and text styles live in the file's local variables and styles.

The old pages (Cancellation flow, Partner cancellation, Partner dashboard, Admin cancellation, Traveller cancellation, Dashboard components, Dashboard system plan) were merged into the new page and removed. Older notes in this repo that mention "section 6" and so on refer to those old pages; use the codes below instead.

Every frame name starts with a code: section, then number. Names read: code · screen · state · device. "P4.1" on a call means the same frame for everyone. The clickable prototype uses the same codes.

| Code | Section |
|---|---|
| 00 | Start here: the whole cancellation flow and every notes board |
| T0 | Traveller · booking box with platform fee & VAT inside the total, tap to see the breakdown, exact pay-later date (3 Dec). The same change is on every listing frame on the Milestone 2 page. T0.2: price lines for each pricing type (6 Dec). |
| T1 | Traveller · listing, the policy as dates |
| T2 | Traveller · checkout and confirmation (T2.3 charged once the host accepts; T2.4–T2.8 payment methods: device wallet first, card brand detection) |
| T3 | Traveller · cancel inside a refund period |
| T4 | Traveller · request a refund (T4.3 ask here, not your bank) |
| T5 | Traveller · request tracker, every state |
| T6 | Traveller · a new date offered by the host (7 Dec) |
| T7 | Traveller · review your trip (12 Dec) |
| P1 | Partner · Today, loading, empty, and the phone More sheet (P1.7). All partner desktop screens use the sidebar (decided 4 Dec). |
| P2 | Partner · Bookings (P2.1: next 7 days, end of list, no Calendar until transport), booking requests, booking page, phone bookings (P2.7), guest sheet (P2.8), contact before/inside 24 h (P2.9) |
| P3 | Partner · cancelling an accepted booking (hard to reach), cancel a day |
| P4 | Partner · all refund requests |
| P5 | Partner · replying to a refund request |
| P6 | Partner · Messages (P6.1: who said what, read receipts), email and WhatsApp |
| P7 | Partner · Listings with type filter and ⋮ menus, listing form with booking cutoff, type picker (P7.3), actions by status (P7.4) |
| P8 | Partner · Money: payouts, statements by year (P8.3), bank details, upcoming month (P8.7). Documents in LKR with the VAT box: monthly statement pages 1 and 2 (P8.6), payout remittance (P8.9), commission invoice (P8.10) |
| P9 | Partner · Account |
| P10 | Partner · Date changes: offer, tell the other side, answer (7 Dec) |
| J | Partner joining: business setup J5–J15 (11 Dec), after submitting J0–J4 (9 Dec) |
| L | Partner · add an experience and send it for review, L0–L10 (11 Dec) |
| P11 | Partner · Reviews: reply, ask us to remove, decisions (12 Dec) |
| P12 | Partner · Availability: one calendar for the business, block dates (20 Dec) |
| P13 | Partner · Transport: listings and the vehicle register (21 Dec) |
| P14 | Partner · Add transport: type picker, steps 1 to 4 per type, review and submit (21 Dec) |
| P15 | Partner · Edit an approved transport listing: instant, review and locked, pending, paused (21 Dec) |
| A1 | Admin · Overview with KPIs, Finance (A1.3, reworked 7 Dec) and its period menu (A1.4) |
| A2 | Admin · deciding a refund |
| A3 | Admin · waiting on partners, applying together |
| A4 | Admin · custom policy approval |
| A5 | Admin · automatic refund checks |
| A6 | Admin · payouts and wallets, six-wallet table (A6.2) |
| A7 | Admin · on a phone (archived 13 Dec: every admin section now has its own phone screens) |
| A8 | Admin · bookings list (A8.0), booking page (A8.1), status (A8.2), list on phones (A8.3–A8.7, 10 Dec) |
| A9 | Admin · Reviews: all reviews, removal requests, held replies (12 Dec) |
| A10 | Admin · Partners: applications, partner page, suspend (13 Dec) |
| A11 | Admin · Listings: every listing by status (13 Dec) |
| A12 | Admin · Travellers: all, watch, blocked (13 Dec) |
| A13 | Admin · Coupons (13 Dec) |
| A14 | Admin · Settings: lists and team roles (13 Dec) |
| D | Early dark mode examples (archived 13 Dec; areas B and D have every screen in dark) |
| C1 | Components with every state, and the developer read-me boards |
| B1–B3 | Planning boards: why the dashboards change, the system, screen inventory |
| X1–X2 | Early boards and plan v1, superseded |

Removed: a duplicate copy of P8.1 that had been left on the old Partner cancellation page.

Akila's 5 Dec comments and what changed: `review-5-dec/README.md`. His 6 Dec comments: `review-6-dec/README.md`. 7 Dec (date changes, payment methods, Finance): `review-7-dec/README.md`.
