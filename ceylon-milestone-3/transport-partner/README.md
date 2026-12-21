# Transport, partner side (Akila's "My Transport" brief, updated 20 Dec)

The brief was written for the old portal. Akila's 20 Dec note says to fit it to the Milestone 3 designs, so these screens reuse the approved partner shell, the Listings page (P7.1), its chips, cards and menus, and the panel pattern from Availability (P12).

Built in batches:

| Batch | Section | Status |
|---|---|---|
| 1 | **P13** Transport listings and the vehicle register | In Figma (web and phone, light and dark) |
| 2 | Add Transport flow: type picker, steps 1 to 4 for each type, Review and submit | Next |
| 3 | Editing an approved listing: instant, review and locked sections, pending and paused states | To do |
| 4 | Traveller page fixes 1 to 16 and the car-with-driver page | To do |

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
