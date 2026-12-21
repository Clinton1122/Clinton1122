# Transport, partner side (Akila's "My Transport" brief, updated 20 Dec)

The brief was written for the old portal. Akila's 20 Dec note says to fit it to the Milestone 3 designs, so these screens reuse the approved partner shell, the Listings page (P7.1), its chips, cards and menus, and the panel pattern from Availability (P12).

Built in batches:

| Batch | Section | Status |
|---|---|---|
| 1 | **P13** Transport listings and the vehicle register | In Figma (web and phone, light and dark) |
| 2 | **P14** Add Transport flow: type picker, steps 1 to 4 for each type, Review and submit | In Figma (web and phone, light and dark) |
| 3 | **P15** Editing an approved listing: instant, review and locked sections, pending and paused states | In Figma (web and phone, light and dark) |
| 4 | Traveller page fixes 1 to 16 and the car-with-driver page | Done, see `traveler-flow/README.md` (TR 9) |

## P13 · Transport listings and vehicles

| Frame | What it shows |
|---|---|
| P13.0 | Notes (web light only) |
| P13.1 | Listings, Transport chip. Banner for vehicle documents, a Listings and Vehicles switch, status chips, search and filters, six cards covering every status, and the Live menu open. |
| P13.2 | Needs attention: a listing sent back, a listing we couldn't approve, and listings with a vehicle whose documents are due. |
| P13.3 | Vehicles: the register, with expiry dates in amber (within 30 days) and red (within 7 days, or expired). |
| P13.4 | Renew a document, open in the row (phone: a sheet). |
| P13.5 | Add a vehicle (phone: a full page with sticky buttons). |
| P13.6 | Empty: no transport yet. "Add a vehicle first" and the help block. |
| P13.7 | Nothing needs attention: the banner is hidden. |
| P13.8 | Search with no results. |
| P13.9 | Loading. |
| P13.10 | Actions by status (phone: a sheet). |

How the brief maps to Milestone 3:

- **"My Transport" is the Transport chip on Listings.** Every listing type shares one page in Milestone 3. The line under the title uses the brief's subtitle.
- **Cards, not a table, for listings.** The approved Listings page uses cards. Each card carries the brief's columns: type, status and pending-change chip, code, vehicle, capacity, price with its unit, rating, and alert lines. Phone stacks them.
- **Vehicles is a table on desktop.** Partners compare expiry dates across vehicles, so a table works better here. Phone uses cards.
- **No KPI cards.** The approved Listings page has none, so the counts are in the line under the title.
- **Status names follow Milestone 3:** Live, With our team, Drafts, Paused, plus Not approved, Archived and Needs attention (its count in red). The brief asks for "Published"; flagged to Akila.
- **Copy rules:** Partners, USD excluding VAT, plates shown only to the partner, no em dashes.

Decisions designed with the brief's recommended option: an expired document gives a red alert and the listing stays live, but that vehicle can't be booked; scooters, motorbikes and bicycles can be several identical vehicles in one listing; bicycles are counted, not registered.

Vehicle pictures are simple drawings by body type, standing in for the partner's photos, the same way the traveller transport pages show "Partner's photo of the vehicle".

`src/gen_trp.py` builds the frames. It reuses `partner-dashboard/gen_dash.py` and the styles in `availability-20-dec/src/gen_avail.py`. Renders are in `screens/`.

## P14 · Add transport

Built on the approved Add an experience screens (L1 to L5): same top bar, stepper, sections, preview and footer. A type picker comes first, then 4 steps and Review and submit, so the stepper has 5 steps like experiences and phone reads "Step 2 of 5".

| Frame | What it shows |
|---|---|
| P14.0 | Notes (web light only) |
| P14.1 | Choose a type: self-drive rental, airport and private transfer, car with driver, each with an example. "You can't change the transport type after your listing is approved." and "Have a fixed route or itinerary? List it as an experience." |
| P14.2 to P14.6 | Self-drive: core details, vehicle and service, logistics and policies, pricing and availability, review. Step 1 is the same for every type. |
| P14.7 to P14.9 | Transfer: vehicle tiers and features, meeting points and booking, route prices. |
| P14.10 to P14.13 | Car with driver: tiers, driver and meals; pick-up zone; day rate with km; review. |
| P14.14 | Transfer review with 2 missing answers, in red, and Submit turned off. |
| P14.15, P14.16 | Self-drive scooters (several identical scooters, helmets, pillion, licence rule) and bicycles (counted, sizes, youngest rider, per day only). |
| P14.17 | Errors on Continue: overview with a phone number and a link blocked, too few photos. |
| P14.18 | Transfer switched to "You accept each one", with the short-notice warning. |
| P14.19 | Draft saved. |
| P14.20 | After submitting: Listings, With our team, with "usually 1 to 2 working days". |
| Phone | Type picker, step 1 errors, self-drive step 2, transfer tiers, car with driver day rate, review with missing answers, sent. |

Every section carries one of the brief's edit-rule tags: Goes live instantly (green), Needs review (amber), Locked after approval (red). Prices are in US$ without VAT; the price box shows what travellers pay and what the partner receives as amounts, with the brief's payout line. Blocked dates link to Availability (P12). Self-drive documents are fixed and shown: home licence, passport, and the Sri Lankan temporary licence from Colombo airport arrivals, with no fee.

`src/gen_tadd.py` runs from the design scratch folder next to the other generators (gen_pph3, gen_lst, gen_kit, gen_trp), the same way as the earlier rounds.

## P15 · Editing an approved listing

An approved listing opens on an edit page, not back in the form. Editing never takes it off the site.

| Frame | What it shows |
|---|---|
| P15.0 | Notes (web light only) |
| P15.1 | Nothing pending. Three groups: Goes live instantly (prices, extras, deposit, confirmation, advance notice, blocked dates, pause), Needs review (title, overview, photos, inclusions, insurance wording, cancellation, locations, vehicles and drivers), Locked after approval (type, pricing model, make and model, plate) with Duplicate as new listing. |
| P15.2, P15.3 | Changing the price inline, then "Live now. New bookings pay from US$46.20 a day. The 3 bookings already made keep their original terms." |
| P15.4 | Review changes collected, with "Submit changes for review". |
| P15.5 | Changes with our team: Live now and Proposed side by side, Withdraw changes. |
| P15.6 | Sent back: red box with the reviewer's note, Discard changes. |
| P15.7, P15.8 | Pause with an optional date to open again by itself; bookings already made go ahead. Paused state with Resume now. |
| P15.9 | Changes approved: upcoming bookings keep the terms they were made under. |
| P15.10 | Save failed, nothing changed. |
| Phone | Edit page, pending, sent back, saved, pause sheet. |

A first submission that fails shows as Not approved on Listings (P13.1) and reopens in the form (P14).

## Experience flow fixes from the brief (21 Dec)

Checked the approved Add an experience screens (L) against the brief's list:

| Brief item | Where it stands |
|---|---|
| Step 4 ends in "Publish" | Already "Submit for review" (L5) |
| Currency selector; funds 3 to 5 business days after | **Fixed in Figma:** the currency field on every price step (L2, L2.1 to L2.5, L10, L10.1, light and dark) is now a fixed "US dollars (USD)" with no dropdown, the hint reads "Prices are in USD. Travellers see their own currency.", and the payout line says "Paid in LKR on Tuesdays and Fridays." Nothing else on those frames changed |
| "Require a deposit at booking" | Not in the designs |
| "Continue to Logistic", grey stepper labels | Already "Continue to itinerary and price", named steps |
| Infants "0-4" against "1-5" | One rule: "Infants under 5" |
| Typos ("RequiredBe", "Itenerary", "canceled") | None in the designs |
| Manual or auto-confirmation, availability calendar, listing preview | L4 confirmation cards, P12 Availability, L5 preview |
| "$20/month" highlight | Left out (L0 notes) |
