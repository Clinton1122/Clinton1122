# Akila's 18 Dec round-off comments on Milestone 3

Everything is on the Figma page **Milestone 3 · All designs (start here)**, in web and phone, light and dark wherever the screen exists. Only what a comment asked for changed. New states are new frames next to the screen they belong to, in code order. Each section was re-flowed and the sections after it moved to make room, so nothing overlaps.

| # | Screen | What changed |
|---|---|---|
| 01 | J10, J6 | Police clearance and first aid are **Recommended**, not Required: "Optional, but travellers trust profiles that have them. Each one adds a badge to your profile." The footer now says "1 thing left" (the NIC photo), so a partner can submit without them. J6 "Have these ready" says the same. |
| 02 | J10 | "Guide licence" is now **Licences and registrations** (optional). It asks for what matches the business type picked on J6: the SLTDA guide licence for Experiences, and says Transport (driving licence and tourist vehicle registration) and Stays (SLTDA registration for the property) are asked for when the partner adds their first vehicle or stay. The exact list needs Akila's OK. |
| 03 | L2, L2.3 (new) | The third format is **Multiple stops**: "A planned route with several stops, in one day or over several days", example "Anuradhapura day trip, 20 stops". L2.3 shows it picked: start time, One day or Several days (a day divider appears only for several days), a list of stops (name, place, time or length, optional photo, Edit, drag to reorder) and a new stop being added. |
| 04 | L2.4 (new) | **Several options** picked: each option has a name, start time, length and its own group price, with "Add another option" (up to 6). "What travellers see on your listing" shows the options as a choice, with prices including the platform fee, and "How this price works" for the option you pick. |
| 05 | L2, L2.1, L2.2, L10.1, L2.5 (new) | The pricing switch is "How is it priced?" with a third choice, **Per person**. L2.5 shows it: price per person, an optional child price, and "How this price works" for 1 adult, 2 adults, or 2 adults and 1 child. The "You receive" amount no longer breaks onto two lines. |
| 06 | A10.2, A10.2a (new) | Checks now list every document the partner sent, with **View** or **Check**. Check opens A10.2a: the document full size with zoom, rotate and download, a "What to check" list, and **Verified / Can't be read / Doesn't match**, with a note. The Checks row then shows "Verified by Akila, 18 Dec". The same view is used for the NIC, police clearance, first aid, BR, SLTDA and insurance. |
| 07 | A10.2, A10.2b (new) | Bank details: **Check** opens A10.2b, which shows bank, branch, account name, account number (with Hide), SWIFT and the passbook photo. It compares the account name with the NIC name, and has Verified / Doesn't match. Bank details added after approval, or changed later in Money, come to **Changes to review** as a bank details change, with the same view. Payouts stay held until it's checked. |
| 08 | A10.2 | New **Business setup answers** card under Account: everything the partner entered in J7 to J11, grouped by step, with the website, Facebook and Instagram as links. "Only our team sees this." |
| 09 | Traveler flow page | Parked, as Akila asked. The vehicle hire screens stay as they are until he has checked his notes. |

Prototype: Check on A10.2 opens A10.2a or A10.2b, and Save check, close or back returns to A10.2. On L2 and its states, the format cards and "Per person" open the matching state. Continue goes to L3. All four areas.

Frame counts: A 158, B 140, C 160, D 160.

## Questions for Akila

- **02:** Is this the right list of licences and registrations for transport and stays?
- **03:** Is up to 40 stops enough? Should each stop have its own photo, or only some?
- **04:** Up to 6 options per experience. Should options be able to differ in group size too, or only time, length and price?
- **06:** Should "Verified" add a badge on the partner's profile for every document type, or only the police clearance, first aid and SLTDA licence?

## Files

`src/` has the generators: `gen_setup.py` (J screens, phones reuse them), `gen_lst.py` (L2), `gen_l14.py` (L2.1, L2.2, L10.1), `gen_l18.py` (new L2.3 to L2.5, web and phone), `gen_adm2.py` (A10.2, A10.2a, A10.2b, web and phone) and `gen_kit.py` (shared styles). `screens/` has renders of the changed and new frames.
