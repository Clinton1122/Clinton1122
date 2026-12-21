# Traveler flow (started 16 Dec)

New Figma page: **Traveler flow**, right after the Milestone 3 page. Akila asked to start the traveller flow while he reviews the Milestone 3 screens.

Section names in Figma (renamed to plain names on 18 Dec, at Akila's request; screen codes inside are unchanged):

| Section | Was |
|---|---|
| Start here · overview of the traveller and Transport work | TF 00 |
| Booking details · driver card for transport bookings | TF 7 |
| Transport · search, results and vehicle listing | TR 1–3 |
| Transport · checkout and confirmation | TR 4–5 |

It starts with one board, **TF 00 · Start here**. It shows the traveller journey in 9 stages (discover, browse, listing, sign in, book and pay, before the trip, trip day, after the trip, account). For each stage it lists the screens that are already designed and approved, with their codes and the page they're on, and what isn't designed yet. It ends with the questions for Akila.

No screens were changed or copied. New work starts from the gaps once Akila answers, in one section per stage, coded TF plus a number. Each screen gets web and phone, light and dark, in Inter, using the traveller tokens and the approved components as they are.

`src/gen_tf0.py` makes the board.

## TF 7 · Driver details on the booking (17 Dec)

One "Your driver" card, right under Pickup on the approved booking details (M 02.2 on phone, D 02.1 on web, and the DK versions for dark). The card is a copy of the approved "Your host" card with only the text changed. Nothing else on the page changed.

- TF7.1: driver added. Name, car and plate show straight away; the phone number shows 24 hours before pickup, the same rule as the host's number (phone).
- TF7.2: within 24 hours and on the day, with the number shown (phone and web, light and dark).
- TF7.3: driver not added yet. The partner adds the driver from their booking page and the traveller gets an email (phone and web).
- TF7.0: notes, plus the questions for Akila (deadline for adding the driver, photo, badge, the partner-side "Add driver" field).

Already in the approved dark booking details (DK M 02.1): the voucher QR code is dark on dark. It needs a white tile so it scans. Not changed here.

## Akila, 17 Dec

Experiences, Transport and Stays are three separate flows that travellers search separately. All three share one business profile, so one partner can have all three types of listing. Transport covers both vehicle hire and taxi. The "traveller flow" is therefore the Transport flow, built on the Experiences flow.

## TR 1–3 · Transport, traveller side (17 Dec)

Built from the approved Milestone 2 traveller site templates (homepage, category, listing) and its shared booking rules, which are unchanged. Only the transport content is new. Web and phone, light and dark. Colours follow the finished site's traveller tokens (see Tokens below).

- **TR1.1 / TR1.2 · Search.** The homepage search gets tabs: Experiences, Transport, Stays (coming soon). Transport has a Taxi or Vehicle hire with driver switch. Taxi: From, To (swap), Pickup date and time, Passengers and bags. Hire: Pick up from, Start, For (days), Passengers and bags. Popular searches become routes.
- **TR2.1 · Results** (Airport to Kandy). Same layout as the category page: route hero with the search box, vehicle type chips (cars, vans, mini-coaches), filters (driver language, luggage, price, free cancellation, pay later, child seat, SLTDA registered driver), sort (adds Most seats). Cards show vehicle type and seats, rating, model, large bags, A/C, partner and languages, the policy pill, and one price for the vehicle for this trip.
- **TR3.1 · Vehicle listing.** Photo gallery (partner's photos, placeholders for now), facts, about, the vehicle, how it works (driver details on the booking, phone 24 h before, as TF 7), pickup and drop-off, included, cancellation policy, transport partner card, reviews, questions, other vehicles.
- **TR3.2 / TR3.3 · Booking box** (web: passengers and pickup time open; phone: the booking sheet, and the sheet with passengers open). Route (with Change), date, pickup time, passengers (adults, children, large and small bags, limited to the vehicle). Price is for the vehicle; platform fee and VAT, the policy, and pay later work exactly as for experiences. Phone uses the same bottom sheet.

Assumptions to confirm with Akila: taxi priced per route for the whole vehicle; hire priced per day; drivers always included (no self-drive); 60 minutes' free airport wait; short stops up to 30 minutes included; the partner confirms within 24 hours, otherwise the booking is released automatically.

## TR 4–5 · Transport checkout and confirmation (17 Dec)

From the approved Milestone 2 checkout and confirmation. Same four steps, sign-in, payment methods, promo code, fees and VAT, pay later and cancellation rules. Web and phone, light and dark.

- **TR4.1 · Trip details** (step 2, in place of Pickup): flight number (optional) and the landing time from the booking, drop-off address (or "tell the driver on the day"), children's ages for free child seats (only when children are booked), notes for the partner, and a line on when the driver's details appear.
- **TR4.2 · When to pay** and **TR4.3 · Payment**: unchanged from experiences, shown with pay later.
- Summary: the vehicle (photo placeholder), the route, date, pickup time and journey length, passengers and bags, one line for the vehicle price.
- **TR5.1 · Booking confirmed** (pay later): "Your ride" with pickup at arrivals and the flight, drop-off, passengers and partner. What happens next adds: the partner confirms within 24 hours (or it's released automatically, not charged, with an email), the driver is added, then meeting the driver at arrivals. "Your driver" shows "Not added yet" until the partner adds them (TF 7 shows the card once added).

Found while building: on the approved Experiences checkout, step 4 (payment) is 22 px wider than a 390 px phone screen, because the card logos don't wrap. Fixed only on the transport checkout (the logos wrap); the approved page is unchanged and needs the same one-line fix.

Next: vehicle hire results and listing (priced per day), then the partner side ("Add a vehicle", like "Add an experience").

`src/gen_tr1.py` (search and results), `src/gen_tr3.py` (listing) and `src/gen_tr4.py` (checkout and confirmation) generate the pages from the Milestone 2 source; `src/cap_tr.js` freezes them into fixed-width frames for Figma.


## TR 6–8 · Vehicle hire with a driver, priced per day (18 Dec)

Figma section: "Transport · vehicle hire by the day". Made from the taxi pages (`src/gen_tr6.py`), so the layout, booking rules, fees, VAT, policy and pay later are the same. The booking rules count one unit per day (5 days × USD 55).

- **TR6.1 · Results** (Kandy, 5 days from Mon 26 Oct): hire search in the hero, cards show the day rate, the total for the trip and the daily km allowance. "Good to know" covers the driver staying with you, the daily price and planning around 150 km a day.
- **TR7.1 · Listing**: from 1 to 14 days, 150 km a day included, driver's meals and room included. How it works: book and share a rough plan, driver on the booking, day 1 pickup, last-day drop-off and settling extra km. Hire questions and reviews.
- **TR7.2 · Dates and days**: one popover for the start date and number of days, with the range shaded on the calendar. Pickup time is for day 1.
- **TR8.1 · Checkout, trip details**: pickup address for day 1, drop-off on the last day (back in Kandy, the airport, or somewhere else), a rough plan for the days, children's ages, notes. Summary: dates, pickup, "5 days × USD 55" and a line on extra distance.
- **TR8.2 · Booked**: dates, pickup, drop-off, passengers, partner; the timeline adds day 1 pickup and the last-day drop-off with extra km.

Assumptions to confirm with Akila: priced per day for the whole vehicle; 1 to 14 days; 150 km a day included, counted over the whole trip, then USD 0.30 a km paid to the partner at the end; the driver's meals and room included; the same driver for the whole hire; drop-off can be somewhere other than the start.

**Parked (Akila, 18 Dec, comment 09):** travellers may also hire vehicles without a driver and should be able to search for either or both. Akila then remembered that hire with a driver was planned as part of the Experiences flow, and is checking his notes. The vehicle hire screens stay as they are until he decides.

## Tokens (18 Dec)

Akila shared the tokens used on the finished traveller site: https://dev2.ceylonnooks.com/design-tokens. All Transport screens now follow them, and the rest of the flow will too. They live in `src/site_tokens.css`, which all three generators load.

The Milestone 2 base already matches the site for page, paper, ink, body, muted, border, primary text and tint, in light and dark. The differences, now applied:

| Token | Site value | Before |
|---|---|---|
| primary-fill (button orange, white text) | #D4431A, hover #BF3A14 | #F15623, hover #D9481A |
| subtle (placeholders), light | #71717A | #A3A3A3 |
| subtle, dark | #8E8E96 | #74747C |
| input, dark | #3F3F46 | #6B6B73 |
| dark surfaces | paper #17171A, border #2C2C31 (Milestone 2) | 14 Dec override: paper #1F1F24, border #3A3A41, field #111114 |

Akila, 18 Dec: the tokens page is the traveller end, so traveller screens follow it, including over the 14 Dec dark values. The partner and admin dashboards keep the Milestone 3 dashboard colours, and the Transport partner and admin screens use those too. New colours are fine where new features need them; they get added to the token list. The approved Milestone 2/3 traveller frames in Figma are unchanged (still the older button orange and 14 Dec dark values).

## TR 9 · Self-drive rental, and the brief's traveller page fixes (21 Dec)

From Akila's My Transport brief. Figma section: "Transport · self-drive rental" (TR9.0 notes, TR1.3, TR9.1, TR9.2), web and phone, light and dark. Made from the vehicle hire page (`src/gen_tr9.py`), so the booking rules, fees, VAT, policy and pay later are unchanged.

- **Search.** Every transport search now has a third option, Self-drive, next to Taxi and Vehicle hire with driver (comment 09). TR1.3 shows it picked: pick up at, pick-up, return, driver's age. TR1.1, TR1.2, TR2.1 and TR6.1 were re-captured with the option.
- **TR9.1 · Self-drive listing** (Toyota Aqua hybrid, Arkam Sahdi Tours): "From USD 41.00 a day, fees included" (the day price the total adds up to); pick-up and return place; extras (child seat, extra driver, pick-up after 10 PM); "Every driver is 23 or older"; self-drive handover steps; the documents, including the Sri Lankan temporary licence with no fee; who can drive; deposit; "Response time about 10 min"; one rating figure.
- **TR9.2** Pick-up and return dates (web), and the booking sheet with extras and the age check (phone).
- **Review sub-ratings by type.** Self-drive: Vehicle condition, Cleanliness, Pick-up experience, Value for money, Ease of booking. Transfers and vehicle hire with driver: Professionalism, Safety, Punctuality, Vehicle comfort, Communication (TR3.1 and TR7.1 re-captured).

Brief fixes 1 to 16: 1, 2, 7, 8, 9, 10, 12 on TR9; 3, 4, 5, 6, 11, 13, 14 already covered by TR1 to TR3 and the shared booking rules; 16 is the vehicle hire pages (TR6 to TR8), which the brief calls "Car with driver". 15 (the disclaimer's company name) waits for Akila.

Two things to confirm: the traveller site's platform fee comes out lower than the 10% shown in the partner price box (US$41.00 against US$41.80 a day), and whether the traveller label should change from "Vehicle hire with driver" to the brief's "Car with driver".
