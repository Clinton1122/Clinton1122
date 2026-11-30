# Loading, empty and error states, and dark mode (items 6 and 7 from the 29 Nov call)

## States

- **Loading:**
  - Grey shapes in the place of the real content, the same size, so nothing jumps.
  - Shown only if data takes longer than 300 ms.
  - The shimmer stops when the user has turned on reduced motion.
- **Empty:** says what will appear and gives one next step.
  - Today: "You're all caught up", with the next trip.
  - Bookings for a new partner: points to the listing and notifications.
  - Refunds: points to History.
  - Count badges are hidden.
- **Error:** shown inside the card that failed, with "Try again". The rest of the page keeps working.

Screens:

| Screen | What it shows |
|---|---|
| e1 | Today, loading |
| e2 | Today, empty |
| e3 | Bookings, empty |
| e4 | Refunds, empty |
| e5 | Admin overview, loading with one failed card |
| e6 | Phone, loading and empty |
| e7 | Notes |

## Dark mode

- **Figma:** the "Ceylon dashboard tokens" collection has Light and Dark modes (34 colours, state colours included). Dark frames use the Dark mode.
- **Code:** the same `--cn-*` names get dark values under `[data-theme="dark"]`, or `prefers-color-scheme: dark` if you want it automatic.
- **Colour rules:**
  - Orange stays the action colour.
  - Status colours are lighter so they stay readable on dark.
  - Photos are dimmed slightly.

| Token | Light | Dark |
|---|---|---|
| ink (text) | #1C1A17 | #F4F0EA |
| body | #4A443D | #D3CBC0 |
| muted | #6B645C | #A79E92 |
| page | #F7F5F2 | #141210 |
| surface | #FFFFFF | #1D1A17 |
| tray | #F0EDE8 | #25211D |
| line | #E7E2DB | #37322C |
| primary | #F15623 | #F26A3D |
| primary text | #C43D12 | #FF9C76 |
| ok / ok-bg | #1F6B44 / #EAF6EE | #7FD4A3 / #16301F |
| warn / warn-bg | #6B4600 / #FFF4DB | #F0C46A / #33290F |
| bad / bad-bg | #9B1C12 / #FEECEB | #FF8A7E / #3A1714 |
| info / info-bg | #244A7A / #E4ECF7 | #93B8E8 / #172638 |

Dark screens:

| Screen | What it shows |
|---|---|
| d1 | Partner Today |
| d2 | Booking page |
| d3 | Admin overview |
| d4 | Phone Today |

## Files and Figma

- **Files:** `gen_states.py` → `states.html`, with renders in `screens/`.
- **Figma, Partner dashboard page:** sections 10 (states) and 11 (dark mode).
