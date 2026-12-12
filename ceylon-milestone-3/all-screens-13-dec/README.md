# Milestone 3: every screen, on desktop and phone, in light and dark (13 Dec)

Everything is on the Figma page **Milestone 3 · All designs (start here)**, top to bottom:

| Group | What's in it |
|---|---|
| 0 · Start here | The whole flow and every notes board |
| 1 · Traveller (T0–T7) · light mode | Listing, booking sheet, checkout, cancel, refund requests, tracker, date changes, reviews |
| 2 · Partner (P1–P11, J, L) · light mode | Today, bookings, cancelling, refunds, messages, listings, money, account, date changes, joining, adding an experience, reviews |
| 3 · Admin (A1–A14) · light mode | Overview, finance, refunds, changes to review, payouts, bookings, reviews, partners, listings, travellers, coupons, settings |
| 4, 5, 6 · dark mode | The same screens in dark mode, same section names with "· dark" |
| 7 · Components and tokens | C1 |
| 8 · Planning boards | B1–B3 |
| 9 · Archive | Superseded, do not build: the old A7 admin phone screens (old bottom bar) and the early dark samples D1–D4 |

In every section the first row is desktop screens, panels and notes, and the row below is the phone screens. Each phone screen has the same code as its desktop screen. Dark screens have the same name with "· dark" at the end.

## New in this update

- **Admin on phones (A1–A9):** a phone version of every admin screen, including the admin menu (A1.5) and the loading state (A1.2). They replace the old A7 screens, which used a bottom bar from before the sidebar decision.
- **Admin sections that weren't designed yet** (from the milestone screen inventory), desktop and phone:
  - A10 Partners: list with applications and suspended, application review (approve, ask for changes, reject), partner page, suspend.
  - A11 Listings: every listing by status.
  - A12 Travellers: list with watch and blocked, traveller page (blocked automatically for card testing).
  - A13 Coupons: list, new coupon. Discounts come from our platform fee, never the partner.
  - A14 Settings: lists partners choose from (listing types, experience types, tour categories, vehicle types, languages, areas), team and roles.
- **Partner phones:** 47 screens for P2–P11, joining (J) and adding an experience (L).
- **Traveller phones:** 29 screens for T0–T5.
- **Dark mode for every screen:** 277 dark screens. Colours bound to the file's colour variables use their Dark mode; other colours are converted to the dark palette. Every text was then checked for at least 3:1 contrast against its background. Card and wallet logos keep their brand colours on white badges.

## Fixes made along the way

- T2.2 confirmation now says the host confirms the pickup "in Ceylon Nooks messages", not WhatsApp, as agreed on 5 Dec.
- Older admin desktop sidebars said "Policies"; they now say "Changes to review", like the newer screens.

## Not covered, on purpose

- No phone or dark versions of notes boards, PDFs (statement, remittance, invoice), the printable guest sheet or emails.
- The clickable prototype links are on the light desktop flows. Phone and dark screens aren't linked yet.
- Older admin desktop sidebars (A1–A6) don't list the new items (Reviews, Partners count, Coupons). The new screens and the phone menu (A1.5) show the full menu.

## Files

- `src/`: the generators for each batch (`gen_aph.py`, `gen_adm2.py`, `gen_pph1–3.py`, `gen_tph.py`, `gen_a12.py`), the shared form kit and the checks (`chk.js` finds anything wider than its frame).
- `figma-scripts/`: the layout routine and the dark mode conversion used in Figma.
- `screens/`: an image of every new screen.
