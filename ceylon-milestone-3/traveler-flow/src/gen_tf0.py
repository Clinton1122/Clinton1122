# Traveler flow, start here board (16 Dec). Maps the journey to screens that already exist; no new UI.
S=[
('1','Discover',[('ok','H 01–05','Homepage v4, search start date and travellers','Milestone 2'),('ok','N 01–05','Header dropdowns, natural search','Milestone 2'),('ok','T 00–09','Trip tools: quiz, best time, budget, visa, packing, phrases','Milestone 2'),('ok','DK H 01','Homepage, dark','Milestone 2')],
 ['Search results page: list, filters, sort, map?','Destination pages (Kandy, Ella…) beyond the category template']),
('2','Browse',[('ok','K 01–02','Category template, no results','Milestone 2'),('ok','E 01–11','Edge scrolling rules on phones','Milestone 2')],
 ['Filters panel and sort on phone','Saved from search (heart) when signed out']),
('3','Listing',[('ok','L 01–09','Listing, booking widget, policy popups, gallery, host profile','Milestone 2'),('ok','M L 01–09','Listing on phone','Milestone 2'),('ok','T0.1–T0.11','Booking box with fees folded in, price lines','Milestone 3'),('ok','T1.1–T1.5','Policy as real dates','Milestone 3'),('ok','T0.7–T0.10','Ask the host','Milestone 3')],
 ['Reviews list with filters (all 128 reviews)','Stays and transport listings (coming soon)']),
('4','Sign in',[('ok','C 00a–00b','Sign in at checkout: Google, Apple, email','Milestone 2'),('ok','T0.8','Log in to message the host','Milestone 3')],
 ['Sign up and log in outside checkout','Email code or password, forgot password','Phone number check, if any']),
('5','Book and pay',[('ok','C 01–C 11','Checkout steps, promo codes, confirmation','Milestone 2'),('ok','C 12a–d · T2.4–T2.8','Device wallet first, card brand detection','Milestone 2, 3'),('ok','T2.1–T2.3','When to pay, charged once the host accepts','Milestone 3')],
 ['Payment failed at checkout (3-D Secure, declined)','Host declines or doesn\'t answer in 24 h: what the traveller sees']),
('6','Before the trip',[('ok','D 01 · D 08 · M 05','My bookings: upcoming, past, cancelled','Desktop 1440, Mobile 390'),('ok','D 02 · D 09','Booking details, payment status','Desktop 1440, Mobile 390'),('ok','D 03–05 · T3–T6','Cancel, refund request, tracker, change date, new date offered','Desktop 1440, Milestone 3'),('ok','D 06','Plan a trip, saved','Desktop 1440, Mobile 390'),('ok','D 07.2','Messages','Desktop 1440, Mobile 390')],
 ['Reminders before the trip (email, WhatsApp, push?)','Host contact shown 24 h before: the screen it appears on']),
('7','Trip day',[],
 ['Voucher or booking code to show the host','Pickup: where, when, who (driver name, car)','Running late or can\'t find the host','Host didn\'t show up: report and refund']),
('8','After the trip',[('ok','T7.0a–T7.2','Review invite, write a review, posted','Milestone 3'),('ok','D 02.5','Past booking, receipt','Desktop 1440')],
 ['Book again or similar trips','Problem after the trip (not a refund request)']),
('9','Account',[('ok','D 07.1','Profile and travel partners','Desktop 1440, Mobile 390'),('ok','D 08.5–09.6','Settings, payment cards, payments list','Desktop 1440, Mobile 390'),('ok','D 07.4–07.5','Help centre, how refunds work','Desktop 1440')],
 ['Notification settings','Delete account and data','Language and currency settings']),
]
Q=[('Scope','What should "traveller flow" cover this milestone: the whole journey end to end, or only the missing pieces? Web and phone, light and dark?'),
('What\'s built','Which traveller screens are live on the site now, and did anything change from the Milestone 2 designs while building? A staging link for the traveller side would help.'),
('Search','How search works today: filters, sort order, map or no map, what a result card shows, and the empty and no-results states.'),
('Sign in','Ways to sign up and log in (Google, Apple, email code, password?). Can travellers check out as a guest? Is the phone number verified?'),
('Trip day','Is there a voucher or booking code? How pickup works (driver details, live location?). What happens if the host or driver doesn\'t show up?'),
('Messages to travellers','The list of emails, WhatsApp and push messages travellers get, and when. Which ones are already built?'),
('Languages and currency','Which languages the traveller site supports, and where travellers change language and currency.'),
('Host declines','When a host declines or doesn\'t answer within 24 hours: what the traveller sees, and is the card released automatically?'),
('Account','Should travellers be able to delete their account themselves? Which notification settings do they get?'),
('Priority','Which part should come first, and is there a date for the first review?')]
def item(st,code,t,where):return f'<div class="it"><span class="ck {st}">{"✓" if st=="ok" else "?"}</span><div><b>{code}</b><span>{t}</span><small>{where}</small></div></div>'
cols=''.join(f'<div class="col"><div class="ch"><em>{n}</em><h3>{t}</h3></div><div class="lbl">Already designed</div>{"".join(item(*x) for x in have) if have else "<p class=none>Nothing yet</p>"}<div class="lbl gap">Not designed yet</div>{"".join(f"<div class=gp>{g}</div>" for g in gaps)}</div>' for n,t,have,gaps in S)
qs=''.join(f'<div class="q"><em>{i}</em><div><b>{a}</b><p>{b}</p></div></div>' for i,(a,b) in enumerate(Q,1))
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}}body{{font-family:Inter,sans-serif;background:#EFECE7;color:#1C1A17}}
.board{{width:2880px;background:#F7F5F2;padding:72px}}
.top{{display:flex;justify-content:space-between;align-items:flex-end;gap:48px}}
.k{{font-size:14px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#C43D12}}
h1{{font-size:56px;line-height:1.1;letter-spacing:-.02em;margin-top:8px}}
.lead{{font-size:18px;line-height:1.55;color:#57534E;max-width:1100px;margin-top:12px}}
.legend{{display:flex;gap:24px;font-size:15px;color:#57534E}}.legend span{{display:flex;align-items:center;gap:8px}}
.row{{display:grid;grid-template-columns:repeat(9,1fr);gap:16px;margin-top:48px}}
.col{{background:#fff;border:1px solid #E7E2DA;border-radius:16px;padding:20px}}
.ch{{display:flex;align-items:center;gap:10px;padding-bottom:16px;border-bottom:1px solid #EFEAE3}}
.ch em{{font-style:normal;width:32px;height:32px;border-radius:50%;background:#1C1A17;color:#fff;display:grid;place-items:center;font-weight:700;font-size:14px;flex:none}}
.ch h3{{font-size:20px;letter-spacing:-.02em}}
.lbl{{font-size:12px;font-weight:700;letter-spacing:.05em;text-transform:uppercase;color:#78716C;margin:16px 0 8px}}.lbl.gap{{color:#B45309}}
.it{{display:flex;gap:10px;padding:8px 0}}.it+.it{{border-top:1px solid #F3EFE9}}
.ck{{width:20px;height:20px;border-radius:50%;display:grid;place-items:center;font-size:11px;font-weight:900;flex:none;margin-top:1px}}.ck.ok{{background:#E7F3EC;color:#1F6B44}}
.it b{{display:block;font-size:14px}}.it span{{display:block;font-size:13px;line-height:1.45;color:#3F3A35;margin-top:2px}}.it small{{display:block;font-size:12px;color:#8A847C;margin-top:2px}}
.none{{font-size:13px;color:#8A847C}}
.gp{{font-size:13px;line-height:1.45;padding:8px 10px;border:1px dashed #E3B86B;background:#FFF8EA;border-radius:10px;margin-top:6px;color:#5C3D06}}
.qs{{margin-top:48px;background:#fff;border:1px solid #E7E2DA;border-radius:20px;padding:36px}}
.qs h2{{font-size:32px;letter-spacing:-.02em}}.qs>p{{font-size:16px;color:#57534E;margin-top:6px}}
.qg{{display:grid;grid-template-columns:repeat(2,1fr);gap:16px 48px;margin-top:24px}}
.q{{display:flex;gap:14px}}.q em{{font-style:normal;width:28px;height:28px;border-radius:50%;background:#FDEFE8;color:#C43D12;display:grid;place-items:center;font-weight:700;font-size:13px;flex:none}}
.q b{{font-size:16px}}.q p{{font-size:15px;line-height:1.5;color:#3F3A35;margin-top:2px}}
.rules{{margin-top:32px;padding-top:24px;border-top:1px solid #EFEAE3;font-size:15px;line-height:1.6;color:#57534E}}.rules b{{color:#1C1A17}}
</style></head><body>
<div class="board" id="tf0" data-name="TF 00 · Start here · traveller journey, what exists and what's missing">
<div class="top"><div><div class="k">Traveler flow · started 16 Dec</div><h1>The traveller journey, end to end</h1>
<p class="lead">Every stage a traveller goes through, the screens that are already designed and approved (with their codes and the page they're on), and what isn't designed yet. Approved screens stay as they are; new work starts from the gaps once Akila answers the questions below.</p></div>
<div class="legend"><span><i class="ck ok" style="display:grid">✓</i>Designed and approved</span><span><i class="gp" style="margin:0;padding:2px 10px">Not designed yet</i></span></div></div>
<div class="row">{cols}</div>
<div class="qs"><h2>What we need from Akila</h2><p>Answers to these let us design the missing parts without guessing.</p><div class="qg">{qs}</div>
<p class="rules"><b>How this page will work:</b> one section per stage, the same codes as the other pages (TF plus a number), web and phone, light and dark, Inter, the traveller tokens (including the new canvas and field tokens for dark), and the approved components reused as they are: the T0.5 booking sheet, the P7.2 cancellation policy and the traveller dashboard.</p></div>
</div></body></html>'''
open('tf0.html','w').write(html);print('ok')
