# Akila's 19 Dec comment: how a new listing shows up in Changes to review

Akila asked (on A4.3): "How does new listing show up?" The queue listed new listings, but only listing edits (A4.2) and profile edits (A4.3) had a review screen.

**New: A4.4 · New listing review** (web and phone, light and dark), in the A4 section on the Milestone 3 page. Figma: https://www.figma.com/design/OdrpDe2uSi0tu6Gsb1Rp1L?node-id=1716-44

Built from A4.2, in the same right-hand panel next to the queue:

- A "New listing" header with the cover photo, who submitted it and the decision date ("not live yet").
- The partner's standing: approved partner since March 2026, 4 live listings, rating, cancellations after accepting, and a link to their partner page.
- "9 of 9 sections new", with "Preview as travellers see it".
- A note that nothing is live yet, and that the partner sees "With our team" on their Listings page (P7.1) until the admin decides.
- Every section open, in the order of the Add an experience steps: basics, photos, itinerary, price, what's included, meeting point (with the map pin), cancellation policy and booking, availability, questions. Each section has its own checks, for example: photos are the partner's own (reverse image search), the price is within the usual range, the policy is within the limit of 4 tiers, the pin matches the address. One check shows a warning (a photo from another place) to show what a problem looks like.
- One decision for the whole listing: "Send back with a note" (the note says which sections to fix) or "Approve and go live".

Prototype: the new listing in the A4.1 to A4.3 queues opens A4.4, in all four areas. On phone, "Changes to review" goes back to the queue.

The A4.0 note now says new listings open in full, with every section's checks and one decision (A4.4).

Frame counts: A 159, B 141, C 161, D 161.

`src/gen_rev.py` (web, frame r4) and `src/gen_aph.py` (phone, frame c44) generate it.
