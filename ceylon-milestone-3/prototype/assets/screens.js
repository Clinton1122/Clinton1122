window.SCREENS=[
{
"key": "p-today",
"user": "Partner",
"area": "Today",
"title": "P1.1 · Today",
"note": "Everything that needs the partner, soonest deadline first. Time left is the headline; colour only on the one that is due next. Click \"Reply to Daniel\" or the tabs.",
"src": "screens/p-today.html",
"phone": false,
"routes": {
"Reply to Daniel": "p-talk",
"Reply to Aisha": "p-refunds",
"Accept or decline": "p-bookings",
"Reply": "p-messages",
"See the payout": "p-money",
"All bookings": "p-bookings",
"Look at Thu 24 Sep": "p-cancel-day",
"Today": "p-today",
"Bookings": "p-bookings",
"Refunds": "p-refunds",
"Messages": "p-messages",
"Listings": "p-listings",
"Money": "p-money",
"Account": "p-account",
"Earnings and payouts": "p-money"
}
},
{
"key": "p-today-ph",
"user": "Partner",
"area": "Today",
"title": "P1.2 · Today · phone",
"note": "Same order as desktop. Bottom tabs on phone in both navigation options.",
"src": "screens/p-today-ph.html",
"phone": true,
"routes": {
"Reply": "p-refunds-ph",
"Today": "p-today-ph",
"Refunds": "p-refunds-ph",
"Bookings": "p-bookings-ph",
"Messages": "p-messages",
"More": "p-more-ph"
}
},
{
"key": "p-today-load",
"user": "Partner",
"area": "Today",
"title": "P1.3 · Today · loading",
"note": "Skeleton shapes match the real cards so nothing jumps. Shown only if data takes longer than 300 ms.",
"src": "screens/p-today-load.html",
"phone": false,
"routes": {
"Today": "p-today",
"Bookings": "p-bookings",
"Refunds": "p-refunds",
"Messages": "p-messages",
"Listings": "p-listings",
"Money": "p-money",
"Account": "p-account",
"Earnings and payouts": "p-money"
}
},
{
"key": "p-today-empty",
"user": "Partner",
"area": "Today",
"title": "P1.4 · Today · nothing needs you",
"note": "Empty states say what will appear and give one next step. Count badges disappear.",
"src": "screens/p-today-empty.html",
"phone": false,
"routes": {
"See tomorrow's trip": "p-booking",
"All bookings": "p-bookings",
"Today": "p-today",
"Bookings": "p-bookings",
"Refunds": "p-refunds",
"Messages": "p-messages",
"Listings": "p-listings",
"Money": "p-money",
"Account": "p-account",
"Earnings and payouts": "p-money"
}
},
{
"key": "p-states-ph",
"user": "Partner",
"area": "Today",
"title": "P1.5 · Today · phone loading and empty",
"note": "",
"src": "screens/p-states-ph.html",
"phone": true,
"routes": {
"Today": "p-today-ph",
"Refunds": "p-refunds-ph",
"Bookings": "p-bookings-ph",
"Messages": "p-messages",
"More": "p-more-ph"
}
},
{
"key": "p-more-ph",
"user": "Partner",
"area": "Today",
"title": "P1.7 · More menu · phone",
"note": "Phones keep the bottom tab bar. More opens Listings, Money, Account, Help and Sign out.",
"src": "screens/p-more-ph.html",
"phone": true,
"routes": {
"Listings": "p-listings",
"Money": "p-money-home-ph",
"Account and bank": "p-account",
"Today": "p-today-ph",
"Refunds": "p-refunds-ph",
"Bookings": "p-bookings-ph",
"Messages": "p-messages",
"More": "p-more-ph"
}
},
{
"key": "p-bookings",
"user": "Partner",
"area": "Bookings",
"title": "P2.1 · Bookings",
"note": "New booking requests sit on top with a 24 h countdown. The traveller's payment is on hold until the partner accepts. Declining does not affect ranking.",
"src": "screens/p-bookings.html",
"phone": false,
"routes": {
"Decline": "p-decline",
"Accept": "p-booking",
"Emma Walsh": "p-booking",
"Today": "p-today",
"Bookings": "p-bookings",
"Refunds": "p-refunds",
"Messages": "p-messages",
"Listings": "p-listings",
"Money": "p-money",
"Account": "p-account",
"Earnings and payouts": "p-money"
}
},
{
"key": "p-bookings-ph",
"user": "Partner",
"area": "Bookings",
"title": "P2.7 · Bookings · phone",
"note": "On narrow screens each booking becomes a card: time and status, guest and experience, then pickup and price. Accept and Decline go full width. No sideways scrolling.",
"src": "screens/p-bookings-ph.html",
"phone": true,
"routes": {
"Accept": "p-booking-ph",
"Decline": "p-decline",
"Today": "p-today-ph",
"Refunds": "p-refunds-ph",
"Bookings": "p-bookings-ph",
"Messages": "p-messages",
"More": "p-more-ph"
}
},
{
"key": "p-referral",
"user": "Partner",
"area": "Bookings",
"title": "P2.10 · Booking details · referral booking",
"note": "Akila, 3 Dec: when a traveller books with the partner's referral code, commission drops and the partner gets half of the remaining platform fee. Amounts only, no percentages.",
"src": "screens/p-referral.html",
"phone": false,
"routes": {
"Today": "p-today",
"Bookings": "p-bookings",
"Refunds": "p-refunds",
"Messages": "p-messages",
"Listings": "p-listings",
"Money": "p-money",
"Account": "p-account",
"Earnings and payouts": "p-money"
}
},
{
"key": "p-guest-sheet",
"user": "Partner",
"area": "Bookings",
"title": "P2.8 · Guest sheet",
"note": "One printable page for the guide: pickup, guests, dietary notes, team and the emergency line. Opened from the Guest sheet button at the top of the booking.",
"src": "screens/p-guest-sheet.html",
"phone": false,
"routes": {
"Today": "p-today",
"Bookings": "p-bookings",
"Refunds": "p-refunds",
"Messages": "p-messages",
"Listings": "p-listings",
"Money": "p-money",
"Account": "p-account",
"Earnings and payouts": "p-money"
}
},
{
"key": "p-bookings-empty",
"user": "Partner",
"area": "Bookings",
"title": "P2.4 · Bookings · no bookings yet",
"note": "",
"src": "screens/p-bookings-empty.html",
"phone": false,
"routes": {
"Today": "p-today",
"Bookings": "p-bookings",
"Refunds": "p-refunds",
"Messages": "p-messages",
"Listings": "p-listings",
"Money": "p-money",
"Account": "p-account",
"Earnings and payouts": "p-money"
}
},
{
"key": "p-decline",
"user": "Partner",
"area": "Bookings",
"title": "P2.2 · Decline a booking request",
"note": "A reason is required; suggesting another date is the default.",
"src": "screens/p-decline.html",
"phone": false,
"routes": {
"Back": "p-bookings",
"Decline and suggest Sat 3 Oct": "p-bookings",
"Today": "p-today",
"Bookings": "p-bookings",
"Refunds": "p-refunds",
"Messages": "p-messages",
"Listings": "p-listings",
"Money": "p-money",
"Account": "p-account",
"Earnings and payouts": "p-money"
}
},
{
"key": "p-request-ph",
"user": "Partner",
"area": "Bookings",
"title": "P2.3 · Booking request · phone",
"note": "",
"src": "screens/p-request-ph.html",
"phone": true,
"routes": {
"Decline": "p-decline",
"Accept booking": "p-booking-ph",
"Today": "p-today-ph",
"Refunds": "p-refunds-ph",
"Bookings": "p-bookings-ph",
"Messages": "p-messages",
"More": "p-more-ph"
}
},
{
"key": "p-booking",
"user": "Partner",
"area": "Bookings",
"title": "P2.5 · Booking details",
"note": "Trip facts first (when, pickup, guests, contact), then the policy, then earnings in LKR with USD and the traveller's currency underneath (Akila's layout). Cancelling is a small link at the bottom of Booking actions.",
"src": "screens/p-booking.html",
"phone": false,
"routes": {
"Guest sheet": "p-guest-sheet",
"Can't run this booking?": "p-help",
"Cancel booking": "p-help",
"Message Emma": "p-messages",
"Offer Emma another date": "p-help",
"Change pickup, guide or vehicle": "p-help",
"Today": "p-today",
"Bookings": "p-bookings",
"Refunds": "p-refunds",
"Messages": "p-messages",
"Listings": "p-listings",
"Money": "p-money",
"Account": "p-account",
"Earnings and payouts": "p-money"
}
},
{
"key": "p-booking-ph",
"user": "Partner",
"area": "Bookings",
"title": "P2.6 · Booking details · phone",
"note": "",
"src": "screens/p-booking-ph.html",
"phone": true,
"routes": {
"Message Emma": "p-messages",
"Today": "p-today-ph",
"Refunds": "p-refunds-ph",
"Bookings": "p-bookings-ph",
"Messages": "p-messages",
"More": "p-more-ph"
}
},
{
"key": "p-booking-actions-ph",
"user": "Partner",
"area": "Bookings",
"title": "Booking actions · phone",
"note": "",
"src": "screens/p-booking-actions-ph.html",
"phone": true,
"routes": {
"Can't run this booking?": "p-help",
"Message Emma": "p-messages",
"Today": "p-today-ph",
"Refunds": "p-refunds-ph",
"Bookings": "p-bookings-ph",
"Messages": "p-messages",
"More": "p-more-ph"
}
},
{
"key": "p-help",
"user": "Partner",
"area": "Bookings",
"title": "P3.1 · Get help with a booking",
"note": "The hard-to-reach cancel: alternatives come first (offer dates, change guide, message). Cancelling is the last option.",
"src": "screens/p-help.html",
"phone": false,
"routes": {
"Cancel a day": "p-cancel-day",
"Contact us": "p-cancel",
"Message": "p-messages",
"Offer dates": "p-booking",
"Today": "p-today",
"Bookings": "p-bookings",
"Refunds": "p-refunds",
"Messages": "p-messages",
"Listings": "p-listings",
"Money": "p-money",
"Account": "p-account",
"Earnings and payouts": "p-money"
}
},
{
"key": "p-cancel",
"user": "Partner",
"area": "Bookings",
"title": "P3.2 · Cancel a booking",
"note": "Warns that cancelling after accepting affects ranking. Goes to our team, not straight to the traveller. No penalty fee for now (Akila, 2 Dec); more than 3% cancelled lowers ranking in relevant searches.",
"src": "screens/p-cancel.html",
"phone": false,
"routes": {
"Send to our team to cancel": "p-cancel-sent",
"Keep the booking": "p-booking",
"Today": "p-today",
"Bookings": "p-bookings",
"Refunds": "p-refunds",
"Messages": "p-messages",
"Listings": "p-listings",
"Money": "p-money",
"Account": "p-account",
"Earnings and payouts": "p-money"
}
},
{
"key": "p-cancel-48",
"user": "Partner",
"area": "Bookings",
"title": "P3.3 · Cancel · trip within 48 hours",
"note": "Too close to cancel online: call us.",
"src": "screens/p-cancel-48.html",
"phone": false,
"routes": {
"Back to the booking": "p-booking",
"Today": "p-today",
"Bookings": "p-bookings",
"Refunds": "p-refunds",
"Messages": "p-messages",
"Listings": "p-listings",
"Money": "p-money",
"Account": "p-account",
"Earnings and payouts": "p-money"
}
},
{
"key": "p-cancel-sent",
"user": "Partner",
"area": "Bookings",
"title": "P3.4 · Cancel · sent",
"note": "",
"src": "screens/p-cancel-sent.html",
"phone": false,
"routes": {
"Back to bookings": "p-bookings",
"Withdraw my request": "p-booking",
"Today": "p-today",
"Bookings": "p-bookings",
"Refunds": "p-refunds",
"Messages": "p-messages",
"Listings": "p-listings",
"Money": "p-money",
"Account": "p-account",
"Earnings and payouts": "p-money"
}
},
{
"key": "p-cancel-day",
"user": "Partner",
"area": "Bookings",
"title": "P3.5 · Cancel a whole day (weather)",
"note": "Earlier design; receipts still in USD.",
"src": "screens/p-cancel-day.html",
"phone": false,
"routes": {
"Keep the trips": "p-help",
"Today": "p-today",
"Bookings": "p-bookings",
"Refunds": "p-refunds",
"Messages": "p-messages",
"Listings": "p-listings",
"Money": "p-money",
"Account": "p-account",
"Earnings and payouts": "p-money"
}
},
{
"key": "p-refunds",
"user": "Partner",
"area": "Refunds",
"title": "P4.1 · Refunds · needs your reply",
"note": "All refund requests in one list, with tabs: Needs your reply, In progress, Closed.",
"src": "screens/p-refunds.html",
"phone": false,
"routes": {
"Reply to Daniel": "p-talk",
"Reply to Aisha": "p-reply",
"Open and reply": "p-reply",
"In progress": "p-refunds-prog",
"Closed": "p-refunds-closed",
"Today": "p-today",
"Bookings": "p-bookings",
"Refunds": "p-refunds",
"Messages": "p-messages",
"Listings": "p-listings",
"Money": "p-money",
"Account": "p-account",
"Earnings and payouts": "p-money"
}
},
{
"key": "p-refunds-ph",
"user": "Partner",
"area": "Refunds",
"title": "P4.4 · Refunds · phone",
"note": "",
"src": "screens/p-refunds-ph.html",
"phone": true,
"routes": {
"Reply to Daniel": "p-reply-ph",
"Reply to Aisha": "p-reply-ph",
"Today": "p-today-ph",
"Refunds": "p-refunds-ph",
"Bookings": "p-bookings-ph",
"Messages": "p-messages",
"More": "p-more-ph"
}
},
{
"key": "p-refunds-prog",
"user": "Partner",
"area": "Refunds",
"title": "P4.2 · Refunds · in progress",
"note": "",
"src": "screens/p-refunds-prog.html",
"phone": false,
"routes": {
"Needs your reply": "p-refunds",
"Closed": "p-refunds-closed",
"Today": "p-today",
"Bookings": "p-bookings",
"Refunds": "p-refunds",
"Messages": "p-messages",
"Listings": "p-listings",
"Money": "p-money",
"Account": "p-account",
"Earnings and payouts": "p-money"
}
},
{
"key": "p-refunds-closed",
"user": "Partner",
"area": "Refunds",
"title": "P4.3 · Refunds · closed (history)",
"note": "Refunds are shown in LKR and the payout they were taken from.",
"src": "screens/p-refunds-closed.html",
"phone": false,
"routes": {
"Needs your reply": "p-refunds",
"In progress": "p-refunds-prog",
"See statement": "p-statements",
"Today": "p-today",
"Bookings": "p-bookings",
"Refunds": "p-refunds",
"Messages": "p-messages",
"Listings": "p-listings",
"Money": "p-money",
"Account": "p-account",
"Earnings and payouts": "p-money"
}
},
{
"key": "p-refunds-closed-ph",
"user": "Partner",
"area": "Refunds",
"title": "P4.5 · Refunds · closed · phone",
"note": "",
"src": "screens/p-refunds-closed-ph.html",
"phone": true,
"routes": {
"Today": "p-today-ph",
"Refunds": "p-refunds-ph",
"Bookings": "p-bookings-ph",
"Messages": "p-messages",
"More": "p-more-ph"
}
},
{
"key": "p-refunds-empty",
"user": "Partner",
"area": "Refunds",
"title": "P4.6 · Refunds · no requests",
"note": "",
"src": "screens/p-refunds-empty.html",
"phone": false,
"routes": {
"See history": "p-refunds-closed",
"Today": "p-today",
"Bookings": "p-bookings",
"Refunds": "p-refunds",
"Messages": "p-messages",
"Listings": "p-listings",
"Money": "p-money",
"Account": "p-account",
"Earnings and payouts": "p-money"
}
},
{
"key": "p-talk",
"user": "Partner",
"area": "Refunds",
"title": "P5.1 · Reply · talk to the traveller first",
"note": "After the call: chat first, before offering a date or a refund. Avoids chargebacks.",
"src": "screens/p-talk.html",
"phone": false,
"routes": {
"Message Daniel": "p-messages",
"Today": "p-today",
"Bookings": "p-bookings",
"Refunds": "p-refunds",
"Messages": "p-messages",
"Listings": "p-listings",
"Money": "p-money",
"Account": "p-account",
"Earnings and payouts": "p-money"
}
},
{
"key": "p-reply",
"user": "Partner",
"area": "Refunds",
"title": "P5.2 · Reply · agree a refund",
"note": "Earlier design; receipt still in USD (to update to LKR).",
"src": "screens/p-reply.html",
"phone": false,
"routes": {
"Send reply to our team": "p-reply-sent",
"Today": "p-today",
"Bookings": "p-bookings",
"Refunds": "p-refunds",
"Messages": "p-messages",
"Listings": "p-listings",
"Money": "p-money",
"Account": "p-account",
"Earnings and payouts": "p-money"
}
},
{
"key": "p-reply-date",
"user": "Partner",
"area": "Refunds",
"title": "P5.3 · Reply · offer another date",
"note": "",
"src": "screens/p-reply-date.html",
"phone": false,
"routes": {
"Offer Sat 26 Sep to Daniel": "p-reply-sent",
"Today": "p-today",
"Bookings": "p-bookings",
"Refunds": "p-refunds",
"Messages": "p-messages",
"Listings": "p-listings",
"Money": "p-money",
"Account": "p-account",
"Earnings and payouts": "p-money"
}
},
{
"key": "p-reply-sent",
"user": "Partner",
"area": "Refunds",
"title": "P5.6 · Reply · sent, with our team",
"note": "Admin confirms any agreement.",
"src": "screens/p-reply-sent.html",
"phone": false,
"routes": {
"Today": "p-today",
"Bookings": "p-bookings",
"Refunds": "p-refunds",
"Messages": "p-messages",
"Listings": "p-listings",
"Money": "p-money",
"Account": "p-account",
"Earnings and payouts": "p-money"
}
},
{
"key": "p-reply-ph",
"user": "Partner",
"area": "Refunds",
"title": "P5.9 · Reply · phone",
"note": "",
"src": "screens/p-reply-ph.html",
"phone": true,
"routes": {
"Send reply": "p-reply-sent-ph",
"Today": "p-today-ph",
"Refunds": "p-refunds-ph",
"Bookings": "p-bookings-ph",
"Messages": "p-messages",
"More": "p-more-ph"
}
},
{
"key": "p-reply-sent-ph",
"user": "Partner",
"area": "Refunds",
"title": "P5.11 · Reply sent · phone",
"note": "",
"src": "screens/p-reply-sent-ph.html",
"phone": true,
"routes": {
"Today": "p-today-ph",
"Refunds": "p-refunds-ph",
"Bookings": "p-bookings-ph",
"Messages": "p-messages",
"More": "p-more-ph"
}
},
{
"key": "p-messages",
"user": "Partner",
"area": "Messages",
"title": "P6.1 · Messages",
"note": "Akila, 6 Dec: the partner's messages sit on the right, the traveller's on the left with their initials and name at the start of each run. Under the partner's messages: Delivered, then Read with the time.",
"src": "screens/p-messages.html",
"phone": false,
"routes": {
"Open booking": "p-booking",
"Today": "p-today",
"Bookings": "p-bookings",
"Refunds": "p-refunds",
"Messages": "p-messages",
"Listings": "p-listings",
"Money": "p-money",
"Account": "p-account",
"Earnings and payouts": "p-money"
}
},
{
"key": "p-listings",
"user": "Partner",
"area": "Listings",
"title": "P7.1 · Listings",
"note": "",
"src": "screens/p-listings.html",
"phone": false,
"routes": {
"New listing": "p-type",
"Today": "p-today",
"Bookings": "p-bookings",
"Refunds": "p-refunds",
"Messages": "p-messages",
"Listings": "p-listings",
"Money": "p-money",
"Account": "p-account",
"Earnings and payouts": "p-money"
}
},
{
"key": "p-type",
"user": "Partner",
"area": "Listings",
"title": "P7.3 · New listing · choose a type",
"note": "The first step of New listing. Experiences open now; Stays and Transport show as coming soon.",
"src": "screens/p-type.html",
"phone": false,
"routes": {
"Start an experience": "p-policy",
"Cancel": "p-listings",
"Today": "p-today",
"Bookings": "p-bookings",
"Refunds": "p-refunds",
"Messages": "p-messages",
"Listings": "p-listings",
"Money": "p-money",
"Account": "p-account",
"Earnings and payouts": "p-money"
}
},
{
"key": "p-menus",
"user": "Partner",
"area": "Listings",
"title": "P7.4 · Listing actions by status",
"note": "The ⋮ menu on each listing card changes with its status, as in the live product.",
"src": "screens/p-menus.html",
"phone": false,
"routes": {
"Today": "p-today",
"Bookings": "p-bookings",
"Refunds": "p-refunds",
"Messages": "p-messages",
"Listings": "p-listings",
"Money": "p-money",
"Account": "p-account",
"Earnings and payouts": "p-money"
}
},
{
"key": "p-policy",
"user": "Partner",
"area": "Listings",
"title": "P7.2 · Listing · custom cancellation policy",
"note": "Custom policies go to admin for approval.",
"src": "screens/p-policy.html",
"phone": false,
"routes": {
"Today": "p-today",
"Bookings": "p-bookings",
"Refunds": "p-refunds",
"Messages": "p-messages",
"Listings": "p-listings",
"Money": "p-money",
"Account": "p-account",
"Earnings and payouts": "p-money"
}
},
{
"key": "p-upcoming",
"user": "Partner",
"area": "Money",
"title": "P8.7 · Upcoming payouts · October",
"note": "Tap a month in the chart to see the upcoming payouts in that month, each marked as an estimate.",
"src": "screens/p-upcoming.html",
"phone": false,
"routes": {
"Back to recent payouts": "p-money",
"Today": "p-today",
"Bookings": "p-bookings",
"Refunds": "p-refunds",
"Messages": "p-messages",
"Listings": "p-listings",
"Money": "p-money",
"Account": "p-account",
"Earnings and payouts": "p-money"
}
},
{
"key": "p-money",
"user": "Partner",
"area": "Money",
"title": "P8.1 · Money · payouts and earnings",
"note": "Payouts every Tuesday and Friday for trips that have started. LKR is the headline (an estimate until released). One transfer per currency, each with its own bank reference.",
"src": "screens/p-money.html",
"phone": false,
"routes": {
"Oct": "p-upcoming",
"Today": "p-today",
"Bookings": "p-bookings",
"Refunds": "p-refunds",
"Messages": "p-messages",
"Listings": "p-listings",
"Money": "p-money",
"Account": "p-account",
"Earnings and payouts": "p-money"
}
},
{
"key": "p-money-home-ph",
"user": "Partner",
"area": "Money",
"title": "P8.8 · Money · payouts overview · phone",
"note": "Akila, 4 Dec: the Money page on a phone. Month chips, the next payout, VAT to pay the IRD, then each payout as a row that opens its detail.",
"src": "screens/p-money-home-ph.html",
"phone": true,
"routes": {
"Fri 25 Sep": "p-money-ph",
"Today": "p-today-ph",
"Refunds": "p-refunds-ph",
"Bookings": "p-bookings-ph",
"Messages": "p-messages",
"More": "p-more-ph"
}
},
{
"key": "p-money-ph",
"user": "Partner",
"area": "Money",
"title": "P8.2 · Money · phone",
"note": "",
"src": "screens/p-money-ph.html",
"phone": true,
"routes": {
"Today": "p-today-ph",
"Refunds": "p-refunds-ph",
"Bookings": "p-bookings-ph",
"Messages": "p-messages",
"More": "p-more-ph"
}
},
{
"key": "p-statements",
"user": "Partner",
"area": "Money",
"title": "P8.3 · Statements",
"note": "Akila, 6 Dec: one year at a time with a year switcher. Twelve statements at most, so no pages. Click PDF to open the September statement.",
"src": "screens/p-statements.html",
"phone": false,
"routes": {
"PDF": "p-statement-pdf",
"Payouts": "p-money",
"Today": "p-today",
"Bookings": "p-bookings",
"Refunds": "p-refunds",
"Messages": "p-messages",
"Listings": "p-listings",
"Money": "p-money",
"Account": "p-account",
"Earnings and payouts": "p-money"
}
},
{
"key": "p-statement-pdf",
"user": "Partner",
"area": "Money",
"title": "P8.6 · Monthly statement · page 1 (PDF)",
"note": "Akila, 6 Dec: LKR only. One line per payout with its LKR total and the reference for each currency transfer. The VAT box says plainly that the partner must declare and pay it to the IRD.",
"src": "screens/p-statement-pdf.html",
"phone": false,
"routes": {
"Today": "p-today",
"Bookings": "p-bookings",
"Refunds": "p-refunds",
"Messages": "p-messages",
"Listings": "p-listings",
"Money": "p-money",
"Account": "p-account",
"Earnings and payouts": "p-money"
}
},
{
"key": "p-statement-pdf2",
"user": "Partner",
"area": "Money",
"title": "P8.6 · Monthly statement · page 2 (PDF)",
"note": "Bookings and refunds in LKR with a Paid in tag, then the VAT to declare for the month.",
"src": "screens/p-statement-pdf2.html",
"phone": false,
"routes": {
"Today": "p-today",
"Bookings": "p-bookings",
"Refunds": "p-refunds",
"Messages": "p-messages",
"Listings": "p-listings",
"Money": "p-money",
"Account": "p-account",
"Earnings and payouts": "p-money"
}
},
{
"key": "p-remit",
"user": "Partner",
"area": "Money",
"title": "P8.9 · Payout remittance (PDF)",
"note": "One payout, one transfer per currency, each with its conversion. Same VAT box.",
"src": "screens/p-remit.html",
"phone": false,
"routes": {
"Today": "p-today",
"Bookings": "p-bookings",
"Refunds": "p-refunds",
"Messages": "p-messages",
"Listings": "p-listings",
"Money": "p-money",
"Account": "p-account",
"Earnings and payouts": "p-money"
}
},
{
"key": "p-invoice",
"user": "Partner",
"area": "Money",
"title": "P8.10 · Commission invoice (PDF)",
"note": "Our fees only, in LKR. It says the VAT on bookings is not on this invoice and is the partner's to pay.",
"src": "screens/p-invoice.html",
"phone": false,
"routes": {
"Today": "p-today",
"Bookings": "p-bookings",
"Refunds": "p-refunds",
"Messages": "p-messages",
"Listings": "p-listings",
"Money": "p-money",
"Account": "p-account",
"Earnings and payouts": "p-money"
}
},
{
"key": "p-bank",
"user": "Partner",
"area": "Money",
"title": "P8.4 · Bank details",
"note": "",
"src": "screens/p-bank.html",
"phone": false,
"routes": {
"Today": "p-today",
"Bookings": "p-bookings",
"Refunds": "p-refunds",
"Messages": "p-messages",
"Listings": "p-listings",
"Money": "p-money",
"Account": "p-account",
"Earnings and payouts": "p-money"
}
},
{
"key": "p-account",
"user": "Partner",
"area": "Account",
"title": "P9.1 · Account",
"note": "",
"src": "screens/p-account.html",
"phone": false,
"routes": {
"Today": "p-today",
"Bookings": "p-bookings",
"Refunds": "p-refunds",
"Messages": "p-messages",
"Listings": "p-listings",
"Money": "p-money",
"Account": "p-account",
"Earnings and payouts": "p-money"
}
},
{
"key": "a-overview",
"user": "Admin",
"area": "Overview",
"title": "A1.1 · Overview · KPIs",
"note": "KPIs Akila asked for: refunds, partner cancellations after accepting, declines, decision time, and partners to watch. Sample numbers.",
"src": "screens/a-overview.html",
"phone": false,
"routes": {
"Owed to partners": "a-finance",
"Refunded to travellers": "a-finance",
"Payouts": "a-payouts",
"All 7": "a-refunds",
"Open": "a-refunds",
"Sofia Ricci": "a-waiting",
"Emma Walsh": "a-decide",
"Bookings": "a-booking",
"Finance": "a-finance",
"Overview": "a-overview",
"Refunds and cancellations": "a-refunds",
"Policies": "a-policy"
}
},
{
"key": "a-finance",
"user": "Admin",
"area": "Overview",
"title": "A1.3 · Finance · platform health and money",
"note": "Akila, 5 Dec: platform health and finance get their own screen under Money, so the overview stays about operations. Revenue by source, VAT, payouts and health. A summary, not the ledger.",
"src": "screens/a-finance.html",
"phone": false,
"routes": {
"Open Payouts": "a-payouts",
"Payouts": "a-payouts",
"Bookings": "a-booking",
"Finance": "a-finance",
"Overview": "a-overview",
"Refunds and cancellations": "a-refunds",
"Policies": "a-policy"
}
},
{
"key": "a-overview-load",
"user": "Admin",
"area": "Overview",
"title": "A1.2 · Overview · loading, one card failed",
"note": "",
"src": "screens/a-overview-load.html",
"phone": false,
"routes": {
"Bookings": "a-booking",
"Finance": "a-finance",
"Overview": "a-overview",
"Refunds and cancellations": "a-refunds",
"Payouts": "a-payouts",
"Policies": "a-policy"
}
},
{
"key": "a-refunds",
"user": "Admin",
"area": "Refunds",
"title": "A2.1 · Refunds · to decide",
"note": "",
"src": "screens/a-refunds.html",
"phone": false,
"routes": {
"With partners": "a-waiting",
"Checks": "a-auto",
"Decline": "a-decide-side",
"Refund USD 192.00 and tell both": "a-overview",
"Review 2": "a-bulk",
"Bookings": "a-booking",
"Finance": "a-finance",
"Overview": "a-overview",
"Refunds and cancellations": "a-refunds",
"Payouts": "a-payouts",
"Policies": "a-policy"
}
},
{
"key": "a-decide",
"user": "Admin",
"area": "Refunds",
"title": "A2.2 · Decide · partner agreed",
"note": "Admin confirms the agreement; both sides are told.",
"src": "screens/a-decide.html",
"phone": false,
"routes": {
"Refund USD 170.24 and tell both": "a-refunds"
}
},
{
"key": "a-decide-side",
"user": "Admin",
"area": "Refunds",
"title": "A2.3 · Decide · partner's side",
"note": "",
"src": "screens/a-decide-side.html",
"phone": false,
"routes": {}
},
{
"key": "a-waiting",
"user": "Admin",
"area": "Refunds",
"title": "A3.1 · Refunds · waiting on partners",
"note": "",
"src": "screens/a-waiting.html",
"phone": false,
"routes": {
"To decide": "a-refunds",
"Checks": "a-auto",
"Bookings": "a-booking",
"Finance": "a-finance",
"Overview": "a-overview",
"Refunds and cancellations": "a-refunds",
"Payouts": "a-payouts",
"Policies": "a-policy"
}
},
{
"key": "a-bulk",
"user": "Admin",
"area": "Refunds",
"title": "A3.2 · Refunds · apply 2 together",
"note": "",
"src": "screens/a-bulk.html",
"phone": false,
"routes": {
"Bookings": "a-booking",
"Finance": "a-finance",
"Overview": "a-overview",
"Refunds and cancellations": "a-refunds",
"Payouts": "a-payouts",
"Policies": "a-policy"
}
},
{
"key": "a-auto",
"user": "Admin",
"area": "Refunds",
"title": "A5.1 · Automatic refund checks",
"note": "",
"src": "screens/a-auto.html",
"phone": false,
"routes": {
"To decide": "a-refunds",
"With partners": "a-waiting",
"Bookings": "a-booking",
"Finance": "a-finance",
"Overview": "a-overview",
"Refunds and cancellations": "a-refunds",
"Payouts": "a-payouts",
"Policies": "a-policy"
}
},
{
"key": "a-refunds-ph",
"user": "Admin",
"area": "Refunds",
"title": "A7.1 · Refunds queue · phone",
"note": "",
"src": "screens/a-refunds-ph.html",
"phone": true,
"routes": {
"Review": "a-decide-ph"
}
},
{
"key": "a-decide-ph",
"user": "Admin",
"area": "Refunds",
"title": "A7.2 · Decide · phone",
"note": "",
"src": "screens/a-decide-ph.html",
"phone": true,
"routes": {
"Refund USD 192.00": "a-refunds-ph"
}
},
{
"key": "a-policy",
"user": "Admin",
"area": "Policies",
"title": "A4.1 · Custom policy approval",
"note": "",
"src": "screens/a-policy.html",
"phone": false,
"routes": {
"Bookings": "a-booking",
"Finance": "a-finance",
"Overview": "a-overview",
"Refunds and cancellations": "a-refunds",
"Payouts": "a-payouts",
"Policies": "a-policy"
}
},
{
"key": "a-booking",
"user": "Admin",
"area": "Bookings",
"title": "A8.1 · Booking page · admin version",
"note": "Akila, 6 Dec: the same page as the partner's booking page, so developers reuse the code, plus admin-only panels: the full money split, partner and traveller records, payment, activity and admin actions.",
"src": "screens/a-booking.html",
"phone": false,
"routes": {
"Refund Emma": "a-refunds",
"Bookings": "a-booking",
"Finance": "a-finance",
"Overview": "a-overview",
"Refunds and cancellations": "a-refunds",
"Payouts": "a-payouts",
"Policies": "a-policy"
}
},
{
"key": "a-wallets6",
"user": "Admin",
"area": "Payouts",
"title": "A6.2 · Payouts · six wallets",
"note": "Four or fewer wallets show as cards; five or more switch to a table with a total in LKR.",
"src": "screens/a-wallets6.html",
"phone": false,
"routes": {
"Bookings": "a-booking",
"Finance": "a-finance",
"Overview": "a-overview",
"Refunds and cancellations": "a-refunds",
"Payouts": "a-payouts",
"Policies": "a-policy"
}
},
{
"key": "a-payouts",
"user": "Admin",
"area": "Payouts",
"title": "A6.1 · Payouts · review and release",
"note": "Review, release, scheduled for Tue/Fri, sent. Wallets show what is held per currency and what is owed. The full ledger is not designed yet.",
"src": "screens/a-payouts.html",
"phone": false,
"routes": {
"Overview": "a-overview",
"Bookings": "a-booking",
"Finance": "a-finance",
"Refunds and cancellations": "a-refunds",
"Payouts": "a-payouts",
"Policies": "a-policy"
}
},
{
"key": "t-pricelines",
"user": "Traveller",
"area": "Book",
"title": "T0.2 · Price lines by pricing type",
"note": "Answer to Akila (WhatsApp, 6 Dec): per person, age prices, private group, and group with extra guests.",
"src": "screens/t-pricelines.html",
"phone": false,
"routes": {}
},
{
"key": "t-refund",
"user": "Traveller",
"area": "Cancel",
"title": "T4.3 · Request a refund",
"note": "Asks the traveller to request here, not through their bank (chargebacks).",
"src": "screens/t-refund.html",
"phone": false,
"routes": {
"Message the host first": "t-dash",
"Continue": "t-dash"
}
},
{
"key": "t-checkout",
"user": "Traveller",
"area": "Book",
"title": "T2.3 · Checkout · request to book",
"note": "Card charged only when the host accepts. Pay later shows the exact charge date.",
"src": "screens/t-checkout.html",
"phone": false,
"routes": {}
},
{
"key": "t-listing",
"user": "Traveller",
"area": "Book",
"title": "Listing (working prototype)",
"note": "The real traveller prototype from Milestone 2 with the cancellation policy shown as dates.",
"src": "../../ceylon-milestone-2/Ceylon-Listing.html",
"live": true,
"phone": false,
"routes": {}
},
{
"key": "t-checkout-live",
"user": "Traveller",
"area": "Book",
"title": "Checkout (working prototype)",
"note": "Pay later shows the exact charge date. Figma: T1 and T2.",
"src": "../../ceylon-milestone-2/Ceylon-Checkout.html",
"live": true,
"phone": false,
"routes": {}
},
{
"key": "t-confirm",
"user": "Traveller",
"area": "Book",
"title": "Confirmation (working prototype)",
"note": "",
"src": "../../ceylon-milestone-2/Ceylon-Confirmation.html",
"live": true,
"phone": false,
"routes": {}
},
{
"key": "t-dash",
"user": "Traveller",
"area": "Cancel",
"title": "Traveller dashboard (working prototype)",
"note": "Cancel, request a refund and track it.",
"src": "../../ceylon-traveller-dashboard/Ceylon-Traveller-Dashboard.html",
"live": true,
"phone": false,
"routes": {}
}
];
window.FLOWS=[["Partner · refund request", ["p-today", "p-talk", "p-messages", "p-refunds", "p-reply", "p-reply-sent", "p-refunds-closed"]], ["Partner · new booking request", ["p-today", "p-bookings", "p-decline", "p-booking"]], ["Partner · cancel an accepted booking (hard to reach)", ["p-booking", "p-help", "p-cancel", "p-cancel-sent"]], ["Partner · money", ["p-today", "p-money", "p-statements", "p-statement-pdf", "p-statement-pdf2", "p-remit", "p-invoice", "p-bank"]], ["Admin · decide a refund", ["a-overview", "a-refunds", "a-decide", "a-waiting"]], ["Admin · payouts", ["a-overview", "a-payouts"]], ["Admin · a booking", ["a-overview", "a-booking", "a-refunds"]], ["Traveller · book and pay later", ["t-listing", "t-checkout-live", "t-checkout", "t-confirm"]], ["Traveller · cancel or ask for a refund", ["t-dash", "t-refund"]]];
