# Traveler flow (started 16 Dec)

New Figma page: **Traveler flow**, right after the Milestone 3 page. Akila asked to start the traveller flow while he reviews the Milestone 3 screens.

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

Built from the approved Milestone 2 traveller site templates (homepage, category, listing) and its shared booking rules, which are unchanged. Only the transport content is new. Web and phone, light and dark. Dark uses Akila's 14 Dec traveller tokens (canvas #0E0E10, paper #1F1F24, field #111114, border #3A3A41, input #62626B), set only on these pages.

- **TR1.1 / TR1.2 · Search.** The homepage search gets tabs: Experiences, Transport, Stays (coming soon). Transport has a Taxi or Vehicle hire with driver switch. Taxi: From, To (swap), Pickup date and time, Passengers and bags. Hire: Pick up from, Start, For (days), Passengers and bags. Popular searches become routes.
- **TR2.1 · Results** (Airport to Kandy). Same layout as the category page: route hero with the search box, vehicle type chips (cars, vans, mini-coaches), filters (driver language, luggage, price, free cancellation, pay later, child seat, SLTDA registered driver), sort (adds Most seats). Cards show vehicle type and seats, rating, model, large bags, A/C, partner and languages, the policy pill, and one price for the vehicle for this trip.
- **TR3.1 · Vehicle listing.** Photo gallery (partner's photos, placeholders for now), facts, about, the vehicle, how it works (driver details on the booking, phone 24 h before, as TF 7), pickup and drop-off, included, cancellation policy, transport partner card, reviews, questions, other vehicles.
- **TR3.2 / TR3.3 · Booking box** (web: passengers and pickup time open; phone: the booking sheet, and the sheet with passengers open). Route (with Change), date, pickup time, passengers (adults, children, large and small bags, limited to the vehicle). Price is for the vehicle; platform fee and VAT, the policy, and pay later work exactly as for experiences. Phone uses the same bottom sheet.

Assumptions to confirm with Akila: taxi priced per route for the whole vehicle; hire priced per day; drivers always included (no self-drive); 60 minutes' free airport wait; short stops up to 30 minutes included; the partner confirms within 24 hours, otherwise the booking is released automatically.

Next: TR4 checkout and confirmation for transport, vehicle hire results and listing (per day), then the partner side ("Add a vehicle", like "Add an experience").

`src/gen_tr1.py` (search and results) and `src/gen_tr3.py` (listing) generate the pages from the Milestone 2 source; `src/cap_tr.js` freezes them into fixed-width frames for Figma.
