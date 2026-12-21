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
