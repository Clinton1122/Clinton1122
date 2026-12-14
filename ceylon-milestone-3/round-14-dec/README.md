# Akila's 13 Dec comments and the 14 Dec WhatsApp notes

Everything is on the Figma page **Milestone 3 · All designs (start here)**. Each change is in web and phone, light and dark, wherever that screen exists. Only what a comment asked for changed. New states are new frames next to the screen they belong to, so nothing that's already approved moved.

## Business setup (J)

| # | Screen | What changed |
|---|---|---|
| 01 | All | Every Milestone 3 screen uses Inter (done 13 Dec). |
| 02 | J6 | "Have these ready" is one list with hairline dividers, not three stacked cards. Item 2 now lists the police clearance and first aid certificates for individual operators. |
| 03 | J7 | Address order: District, then City or town (a list filtered by district, "Not listed? Type it."), then Postal code (filled in from the town, editable), then Street address. |
| 04 | J8, J12, J13, J14 | About your business: at least 300 characters, "300 to 800 works best". J8 shows a 314-character sample (met). J13 says "Write at least 300 characters. 188 to go." |
| 05 | J8, J14 | "+ Other" chip on Languages and Where you operate. J8 shows an added place ("Haputale ×") with a "Type a town or area" field and a note that our team checks new places before travellers can filter on them. |
| 06 | J8 | New "Online presence · Optional" block: Website, Facebook, Instagram, TripAdvisor, Other. Only our team sees these. Not shown on the profile. |
| 07 | J9, J15 | TIN is required for companies ("Needed for companies"). Still optional for individuals. |
| 08 | J10 | New "Police clearance and first aid · Required" block for individuals, with the same uploaded and upload states as the NIC. |

## Add an experience (L) and listings

| # | Frame | What's new |
|---|---|---|
| 11 | L2.1 | Starts at: Custom picked. Hour, minute and AM/PM fields, Sri Lanka time, "Ends at" updates. The hint explains that Sunrise changes through the year ("Sunrise, about 6:05 AM"). |
| 12 | L2.2, L10.1 | Price changes with group size: a table of sizes (1 to 2, 3 to 4, 5 to 6) with a price each, "+ Add a size", and "How this price works" for the size you pick. Amounts only. |
| 13, 14 | L2, L10 | No rates next to the platform fee or commission (done 13 Dec). |
| 15 | L3.1 | Add a question: a new question and answer open inline with suggestions, Save and Cancel. Saved questions have Edit and Delete. Up to 8. |
| 16 | L4 | Uses the approved P7.2 booking cutoff and cancellation policy (done 13 Dec). |
| 17 | L4.1 | Add-ons with none yet: title, Optional tag, one line, "+ Add an add-on". |
| 18 | L4.2 | Add an add-on: name, price before VAT, charged per person, group or vehicle, optional limit and description, Save and Cancel. The rest of L4 is the approved version. |
| 19 | L6 | The listings part of L6 uses the P7.1 cards and filters, with the new listing marked "With our team". |
| 20 | A11.1 | Admin listings table has P7.1's two filter rows (type, then status with counts) and a partner or listing search. |

## Traveller

| # | Frame | What's new |
|---|---|---|
| 22 | T7.0a, T7.0b, T7.0c (phone) | Where a review starts: the notification and email after the trip, My trips > past booking > Write a review, and the listing's reviews, where "Write a review" shows only for a completed booking. All three say that only travellers who completed the trip can review. |
| 24 | A9 | Checked after the font change. The held reply in A9.3 was rebuilt as one wrapping line so the highlighted words no longer collide. |

## Traveller dark mode (WhatsApp, 14 Dec)

The page background and the cards used the same token (paper), so the pricing card, the host card and the fields blended into the page. Light mode is unchanged. Two new tokens in **Ceylon colours**, and three dark values changed:

| Token | Light | Dark | Use |
|---|---|---|---|
| canvas (new) | #FFFFFF | #0E0E10 | Page background |
| paper | #FFFFFF | **#1F1F24** (was #17171A) | Cards: pricing card, host card, chips |
| field (new) | #FFFFFF | #111114 | Input backgrounds, a step darker than the card |
| border | #E8E8EB | **#3A3A41** (was #2C2C31) | Card edges |
| input | #D4D4D8 | **#62626B** (was #46464D) | Input borders |

Applied to every DK frame on the Milestone 2 page (16 frames) and to the traveller dark frames on the Milestone 3 page. Before and after images are in `screens/`.

## Questions for Akila

- **08:** How recent must the police clearance be (for example, issued in the last 6 months)? Does the first aid certificate apply to every individual operator, or only guides?
- **10 (parked):** Format selection, to settle on a call before designing.
- **21 (T0.7 "Wrong"):** T0.7 is now the approved booking sheet again. Is anything still wrong on it?

## Files

- `src/`: the generators for this round. `gen_setup.py` and `gen_pph3.py` cover J, `gen_l14.py` the new L states, `gen_t7e.py` the review entry points and `gen_adm2.py` A11.1. `inter14.css` and `inject.py` add Inter to the generated pages.
- `screens/`: an image of each new or changed screen, plus the dark mode before and after images.
