# P12 · Availability (Akila, 20 Dec)

Akila's note: one calendar for each business profile. Partners use it to block dates for Transport and Stays. Partners with Experiences use it too, so they no longer pause a listing and forget to turn it back on. A blocked period comes back online by itself on the set day.

In Figma: section **P12** on the Milestone 3 page, in all four areas (web and phone, light and dark), in the Partner row next to L. The sidebar has a new item, **Availability**, under Your business, after Listings. On phone it sits under More.

| Frame | What it shows |
|---|---|
| P12.0 | Notes (web light only) |
| P12.1 | The calendar. Two weeks, one row for each experience and each vehicle. Cells show bookings, full days, days the listing doesn't run and blocks. Filters: Everything, Experiences, Transport vehicles, Stays (coming soon). Phone: a month view, then the day's list. |
| P12.2 | Block dates panel (phone: a sheet). From and To dates, quick picks, Everything or chosen listings and vehicles, and an optional reason only the partner sees. It says when the block ends and warns about bookings already in those dates. |
| P12.3 | After blocking: the block shows on the calendar and in "Your blocks", with a toast and Undo. |

How it works:

- A block stops new bookings only. Listings stay live; travellers see the dates as unavailable and never see the reason.
- Bookings already in the dates still go ahead. The partner is told and can open the booking.
- When the block ends, the dates open again by themselves. There is nothing to switch back on.
- Vehicles are blocked by vehicle, so a van in for service blocks every listing that uses it.

Prototype: Block dates opens P12.2, Block 4 days goes to P12.3, Cancel, × and Undo go back to P12.1. Sidebar Listings opens P7.1.

Open questions for Akila:

1. Should a partner be able to block part of a day (for example, mornings only), or whole days only? Designed for whole days.
2. Stays: same calendar with one row per room or unit? Shown as "coming soon".

`src/gen_avail.py` builds the frames; it reuses the partner shell from `partner-dashboard/gen_dash.py`. Renders are in `screens/`.

## 23 Dec · completing the calendar (before the break, as Akila asked)

| Frame | What it shows |
|---|---|
| P12.0 | Notes, updated with the new states |
| P12.4 | Month view, with a day panel (the block, the booking that still goes ahead, Block more dates) |
| P12.5 | Block dates with "Choose listings or vehicles": vehicles and experiences ticked separately; blocking a vehicle closes it on every listing that uses it |
| P12.6 | Edit a block: shorter dates, when it opens again, the booking still in the dates, Remove block |
| P12.7 | Remove a block: the dates open straight away; bookings aren't affected |
| P12.8 | Days it runs and bookings a day, with a change for one date; goes live as soon as it's saved |
| Phone | P12.5, P12.6 and P12.8 as sheets |

Prototype: Month and By listing switch views; Choose listings or vehicles opens P12.5; Edit and Remove on a block open P12.6 and P12.7; the Dambulla row opens P12.8.

Travellers see blocked and closed dates crossed out in the date picker, the same as sold-out dates on the traveller pages today (TR3, TR9.2), so no new traveller screen is needed.

`src/gen_avail2.py` builds these frames from `gen_avail.py`.
