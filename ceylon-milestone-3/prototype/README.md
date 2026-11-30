# Clickable prototype (item 8 from the 29 Nov call)

Two ways to click through the same flows:

- **Online:** https://claude.ai/artifact/BixLJ4R1MHb7ngj4tzjgJU (private; share it from the page's Share menu).
- **Locally:** open `index.html` in a browser, straight from this folder. No server is needed.
- **In Figma:** open the page "Milestone 3 · All designs (start here)" and press Present. It has five starting points: Partner desktop, Partner phone, Admin, Admin phone and Traveller request a refund. 249 buttons, links and tabs are linked.

## What's in it

- **Users:** Partner, Admin and Traveller, with Desktop and Phone for each.
- **Clicking:** buttons, links and tabs move between screens. "Show clickable areas" outlines them.
- **Dark mode:** a toggle for all partner and admin screens.
- **Notes:** the right-hand panel shows what each screen is for, the decision behind it, and where each click goes.
- **Flow map:** the main journeys, step by step.
  - Partner: refund request, new booking request, cancelling an accepted booking (hard to reach), money.
  - Admin: deciding a refund, payouts.
  - Traveller: booking with pay later, cancelling or asking for a refund.
- **Traveller screens:** these open the working prototypes from Milestone 2 and the traveller dashboard, so the folder has to stay inside the repo.

## For the developers (Cursor, SvelteKit or React)

- Each file in `screens/` is plain HTML and CSS built from the same source as the Figma frames.
- Colours are CSS variables that match the Figma variables:
  - Code names are `--cn-*`; the screen CSS uses the short names (`--ink`, `--pri`, …).
  - The Dark values are in `assets/dark-tokens.css`.
- The prototype shell (`index.html`) is only for review and shouldn't be shipped. Rebuild the screens as components:
  - Use the component sheet in Figma: Button, Status pill, Nav tab, Deadline clock, Receipt row, Reply option, Policy tier.
  - Use the states on the Figma Components page.
- Screens marked "Earlier design" still show USD receipts. In the product, partner amounts are LKR first.

## Rebuilding

`src/gen_proto.py` reads the built pages in the design working folder and writes `screens/` and `assets/screens.js`. `src/proto_screen.js` is the small script inside each screen that sends clicks to the shell.
