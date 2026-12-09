# Partner joining: after submitting the profile (9 Dec)

We created two test partner accounts on app2, one individual and one company. Their emails and password are kept out of this repo. The individual account was submitted with documents marked TEST, which got us to the screen Akila doesn't like (`live/live-under-review.png`).

**The redesign is in Figma, section J (under the partner dashboard):**
- **J1 Under review:**
  - A real decision date and the submitted time, instead of "1 to 2 business days".
  - A "Get ready to go live" checklist, led by drafting the first experience, then bank details and photos.
  - What you sent and what our team checks.
  - Edit your profile without losing your place in the queue, and message the partner team.
  - Locked menu items say "After approval".
- **J2 Needs changes:** only the items to fix, each with the reviewer's note and a button that goes straight to it, then "Send back for review".
- **J3 Approved:** goes straight to publishing the draft written while waiting.
- **J4 Phone:** the same content, cut down for a small screen.

**Depends on:** partners being able to save experience drafts before they're approved.

**Bug found:** a company that answers "Not yet" for SLTDA can't submit. The server returns "Could not save profile" because `sltda_registration_number` can't be null in `tour_agency_profiles`.
