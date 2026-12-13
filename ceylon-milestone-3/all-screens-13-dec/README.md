# Milestone 3: every screen, on desktop and phone, in light and dark (13 Dec)

Everything is on the Figma page **Milestone 3 · All designs (start here)**, in four areas: web on the left, phone on the right, light mode on top and dark mode below.

| Area | What's in it |
|---|---|
| A · Web (desktop) · light mode | 148 frames: Traveller, Partner (P, J joining, L listings), Admin |
| C · Phone · light mode | 148 phone frames, same rows |
| B · Web (desktop) · dark mode | 130 frames |
| D · Phone · dark mode | 148 frames |

Each area has a row per user, and each row has its flow sections side by side, named "<flow> · web|phone · light|dark". Start here, components (C1), planning boards (B1–B3) and the archive sit above the four areas. Each phone screen has the same code as its web screen. Dark screens have the same name with "· dark" at the end.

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
- **Clickable prototype in all four areas** (web light, web dark, phone light, phone dark). There's one named starting point per flow (132 in total), and every screen can be reached. Main buttons go to the next screen; Back, Cancel and Close go back; the sidebar, phone tab bar and admin menu (A1.5) open their sections. Screens that only show a state move on with a click anywhere.
- **T0.7–T0.10 phone screens rebuilt** as real 390-wide screens in light and dark; they used to be cropped screenshots. T0.7 is the approved T0.5 booking sheet with the "Ask Aravinda a question" link (corrected 13 Dec). T0.8 (sign in) uses the real Google, Apple and email marks.
- **P1.5** (two phones in one frame) is split into P1.3 loading and P1.4 nothing needs you.
- **T0.5 and T0.6 phone footers** now match their mode: light footer in light mode, dark in dark.
- **Dark mode for every screen:** 277 dark screens. Colours bound to the file's colour variables use their Dark mode; other colours are converted to the dark palette. Every text was then checked for at least 3:1 contrast against its background. Card and wallet logos keep their brand colours on white badges.

## Fixes made along the way

- 13 Dec, fonts (Akila): every screen on the Milestone 3 page now uses Inter, like the traveller dashboard. Manrope body text and Bricolage Grotesque headings were replaced in the partner and admin screens (and the few traveller screens that had them), web and phone, light and dark, plus the Dashboard text styles. Weights: Regular, Medium, Semi Bold and Bold stay the same; Manrope ExtraBold became Inter Bold; headings are Inter Bold at −2% letter spacing, like the traveller headings. Sizes are unchanged. Rows, cards and boxes that no longer fitted were refitted. The older HTML prototypes in this repo still name Manrope and Bricolage; Figma is the reference.

- 13 Dec: L4 (web and phone, light and dark) now uses the approved P7.2 booking cutoff and cancellation policy components unchanged; L5's summary matches. L2 and L10 price checks show amounts only, no rates (Akila's comment 17, 5 Dec).

- T2.2 confirmation now says the host confirms the pickup "in Ceylon Nooks messages", not WhatsApp, as agreed on 5 Dec.
- Older admin desktop sidebars said "Policies"; they now say "Changes to review", like the newer screens.

## Not covered, on purpose

- No phone or dark versions of notes boards, PDFs (statement, remittance, invoice), the printable guest sheet or emails.
- Web dark links to PDFs and the printable guest sheet open the light versions, as those documents have no dark version.
- Older admin desktop sidebars (A1–A6) don't list the new items (Reviews, Partners count, Coupons). The new screens and the phone menu (A1.5) show the full menu.

## Files

- `src/`: the generators for each batch (`gen_aph.py`, `gen_adm2.py`, `gen_pph1–3.py`, `gen_tph.py`, `gen_a12.py`, `gen_ask.py` for T0.7–T0.10), the shared form kit and the checks (`chk.js` finds anything wider than its frame).
- `figma-scripts/`: the layout routine, the dark mode conversion and the prototype wiring (`proto.js`) used in Figma.
- `screens/`: an image of every new screen.
