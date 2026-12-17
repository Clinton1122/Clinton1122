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
