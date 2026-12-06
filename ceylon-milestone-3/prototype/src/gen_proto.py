# Item 8 (29 Nov call): clickable prototype. Builds ceylon-milestone-3/prototype/ from the same HTML the Figma frames come from.
import os,re,json,shutil
D=os.path.dirname(os.path.abspath(__file__))
OUT='/home/user/Clinton1122/ceylon-milestone-3/prototype'
exec(open(os.path.join(D,'gen_states.py')).read().split('allcss=')[0])   # DARK, LIGHT, darkify
shutil.rmtree(OUT+'/screens',ignore_errors=True);os.makedirs(OUT+'/screens');os.makedirs(OUT+'/assets',exist_ok=True)
SRC={'dash':'dash-built.html','bk':'bk-built.html','nav':'nav-built.html','v3':'v3-built.html','pc':'partner-built.html','m2':'money2-built.html','st':'states-built.html','ad':'adminx-built.html','a2':'admin2-built.html','dc':'docs-built.html','d6':'dec6-built.html'}
cache={}
def load(src):
    if src in cache: return cache[src]
    s=open(os.path.join(D,SRC[src])).read();head,rest=s.split('<body>',1);body=rest.rsplit('</body>',1)[0]
    parts=re.split(r'(?=<div class="fig-frame)',body);pre=parts[0]
    fr={re.match(r'<div class="fig-frame[^"]*" id="([^"]+)"',p).group(1):p for p in parts[1:]}
    fonts=re.findall(r'@font-face\s*\{[^}]*\}',head)
    for f in fonts: head=head.replace(f,'')
    css=''.join(re.findall(r'<style>([\s\S]*?)</style>',head))
    cache[src]=(head,pre,fr,fonts,css);return cache[src]
FONTS=load('dash')[3]
open(OUT+'/assets/fonts.css','w').write('\n'.join(FONTS))
open(OUT+'/assets/dark-tokens.css','w').write(':root[data-theme="dark"],.dk{'+DARK+'}\n.dk{color:var(--ink)}\n')
SCREEN_JS=open(os.path.join(D,'proto_screen.js')).read()
# key, src, frame id, user, area, title, note
S=[
 # partner
 ('p-today','dash','z1','Partner','Today','Today','Everything that needs the partner, soonest deadline first. Time left is the headline; colour only on the one that is due next. Click "Reply to Daniel" or the tabs.'),
 ('p-today-ph','dash','z13','Partner','Today','Today · phone','Same order as desktop. Bottom tabs on phone in both navigation options.'),
 ('p-today-load','st','e1','Partner','Today','Today · loading','Skeleton shapes match the real cards so nothing jumps. Shown only if data takes longer than 300 ms.'),
 ('p-today-empty','st','e2','Partner','Today','Today · nothing needs you','Empty states say what will appear and give one next step. Count badges disappear.'),
 ('p-states-ph','st','e6','Partner','Today','Today · phone loading and empty',''),
 ('p-more-ph','dash','z18','Partner','Today','More menu · phone','Phones keep the bottom tab bar. More opens Listings, Money, Account, Help and Sign out.'),
 ('p-bookings','d6','e1','Partner','Bookings','Bookings','New booking requests sit on top with a 24 h countdown. The traveller\'s payment is on hold until the partner accepts. Declining does not affect ranking.'),
 ('p-bookings-ph','dash','z19','Partner','Bookings','Bookings · phone','On narrow screens each booking becomes a card: time and status, guest and experience, then pickup and price. Accept and Decline go full width. No sideways scrolling.'),
 ('p-referral','bk','k5','Partner','Bookings','Booking details · referral booking','Akila, 3 Dec: when a traveller books with the partner\'s referral code, commission drops and the partner gets half of the remaining platform fee. Amounts only, no percentages.'),
 ('p-guest-sheet','bk','k3','Partner','Bookings','Guest sheet','One printable page for the guide: pickup, guests, dietary notes, team and the emergency line. Opened from the Guest sheet button at the top of the booking.'),
 ('p-bookings-empty','st','e3','Partner','Bookings','Bookings · no bookings yet',''),
 ('p-decline','v3','b2','Partner','Bookings','Decline a booking request','A reason is required; suggesting another date is the default.'),
 ('p-request-ph','v3','b5','Partner','Bookings','Booking request · phone',''),
 ('p-booking','bk','k1','Partner','Bookings','Booking details','Trip facts first (when, pickup, guests, contact), then the policy, then earnings in LKR with USD and the traveller\'s currency underneath (Akila\'s layout). Cancelling is a small link at the bottom of Booking actions.'),
 ('p-booking-ph','bk','k2','Partner','Bookings','Booking details · phone',''),
 ('p-booking-actions-ph','dash','z14','Partner','Bookings','Booking actions · phone',''),
 ('p-help','dash','z4','Partner','Bookings','Get help with a booking','The hard-to-reach cancel: alternatives come first (offer dates, change guide, message). Cancelling is the last option.'),
 ('p-cancel','dash','z5','Partner','Bookings','Cancel a booking','Warns that cancelling after accepting affects ranking. Goes to our team, not straight to the traveller. No penalty fee for now (Akila, 2 Dec); more than 3% cancelled lowers ranking in relevant searches.'),
 ('p-cancel-48','dash','z6','Partner','Bookings','Cancel · trip within 48 hours','Too close to cancel online: call us.'),
 ('p-cancel-sent','dash','z7','Partner','Bookings','Cancel · sent',''),
 ('p-cancel-day','pc','c1','Partner','Bookings','Cancel a whole day (weather)','Earlier design; receipts still in USD.'),
 ('p-refunds','v3','r2','Partner','Refunds','Refunds · needs your reply','All refund requests in one list, with tabs: Needs your reply, In progress, Closed.'),
 ('p-refunds-ph','v3','r5','Partner','Refunds','Refunds · phone',''),
 ('p-refunds-prog','v3','r3','Partner','Refunds','Refunds · in progress',''),
 ('p-refunds-closed','v3','r4','Partner','Refunds','Refunds · closed (history)','Refunds are shown in LKR and the payout they were taken from.'),
 ('p-refunds-closed-ph','v3','r6','Partner','Refunds','Refunds · closed · phone',''),
 ('p-refunds-empty','st','e4','Partner','Refunds','Refunds · no requests',''),
 ('p-talk','v3','r7','Partner','Refunds','Reply · talk to the traveller first','After the call: chat first, before offering a date or a refund. Avoids chargebacks.'),
 ('p-reply','pc','r1','Partner','Refunds','Reply · agree a refund','Earlier design; receipt still in USD (to update to LKR).'),
 ('p-reply-date','pc','r2a','Partner','Refunds','Reply · offer another date',''),
 ('p-reply-sent','pc','r2d','Partner','Refunds','Reply · sent, with our team','Admin confirms any agreement.'),
 ('p-reply-ph','pc','m1','Partner','Refunds','Reply · phone',''),
 ('p-reply-sent-ph','pc','m3','Partner','Refunds','Reply sent · phone',''),
 ('p-messages','d6','e2','Partner','Messages','Messages','Akila, 6 Dec: the partner\'s messages sit on the right, the traveller\'s on the left with their initials and name at the start of each run. Under the partner\'s messages: Delivered, then Read with the time.'),
 ('p-listings','dash','z8','Partner','Listings','Listings',''),
 ('p-type','dash','z16','Partner','Listings','New listing · choose a type','The first step of New listing. Experiences open now; Stays and Transport show as coming soon.'),
 ('p-menus','dash','z17','Partner','Listings','Listing actions by status','The ⋮ menu on each listing card changes with its status, as in the live product.'),
 ('p-policy','pc','p1','Partner','Listings','Listing · custom cancellation policy','Custom policies go to admin for approval.'),
 ('p-upcoming','m2','m3','Partner','Money','Upcoming payouts · October','Tap a month in the chart to see the upcoming payouts in that month, each marked as an estimate.'),
 ('p-money','m2','m1','Partner','Money','Money · payouts and earnings','Payouts every Tuesday and Friday for trips that have started. LKR is the headline (an estimate until released). One transfer per currency, each with its own bank reference.'),
 ('p-money-home-ph','m2','m4','Partner','Money','Money · payouts overview · phone','Akila, 4 Dec: the Money page on a phone. Month chips, the next payout, VAT to pay the IRD, then each payout as a row that opens its detail.'),
 ('p-money-ph','m2','m2','Partner','Money','Money · phone',''),
 ('p-statements','d6','e3','Partner','Money','Statements','Akila, 6 Dec: one year at a time with a year switcher. Twelve statements at most, so no pages. Click PDF to open the September statement.'),
 ('p-statement-pdf','dc','d1','Partner','Money','Monthly statement · page 1 (PDF)','Akila, 6 Dec: LKR only. One line per payout with its LKR total and the reference for each currency transfer. The VAT box says plainly that the partner must declare and pay it to the IRD.'),
 ('p-statement-pdf2','dc','d2','Partner','Money','Monthly statement · page 2 (PDF)','Bookings and refunds in LKR with a Paid in tag, then the VAT to declare for the month.'),
 ('p-remit','dc','d3','Partner','Money','Payout remittance (PDF)','One payout, one transfer per currency, each with its conversion. Same VAT box.'),
 ('p-invoice','dc','d4','Partner','Money','Commission invoice (PDF)','Our fees only, in LKR. It says the VAT on bookings is not on this invoice and is the partner\'s to pay.'),
 ('p-bank','dash','z11','Partner','Money','Bank details',''),
 ('p-account','dash','z12','Partner','Account','Account',''),
 # admin
 ('a-overview','nav','s2','Admin','Overview','Overview · KPIs','KPIs Akila asked for: refunds, partner cancellations after accepting, declines, decision time, and partners to watch. Sample numbers.'),
 ('a-finance','nav','s6','Admin','Overview','Finance · platform health and money','Akila, 5 Dec: platform health and finance get their own screen under Money, so the overview stays about operations. Revenue by source, VAT, payouts and health. A summary, not the ledger.'),
 ('a-overview-load','st','e5','Admin','Overview','Overview · loading, one card failed',''),
 ('a-refunds','a2','a1','Admin','Refunds','Refunds · to decide',''),
 ('a-decide','ad','a2a','Admin','Refunds','Decide · partner agreed','Admin confirms the agreement; both sides are told.'),
 ('a-decide-side','ad','a2b','Admin','Refunds','Decide · partner\'s side',''),
 ('a-waiting','a2','a3','Admin','Refunds','Refunds · waiting on partners',''),
 ('a-bulk','a2','a4','Admin','Refunds','Refunds · apply 2 together',''),
 ('a-auto','a2','a6','Admin','Refunds','Automatic refund checks',''),
 ('a-refunds-ph','ad','a7','Admin','Refunds','Refunds queue · phone',''),
 ('a-decide-ph','ad','a8','Admin','Refunds','Decide · phone',''),
 ('a-policy','a2','a5','Admin','Policies','Custom policy approval',''),
 ('a-booking','d6','e4','Admin','Bookings','Booking page · admin version','Akila, 6 Dec: the same page as the partner\'s booking page, so developers reuse the code, plus admin-only panels: the full money split, partner and traveller records, payment, activity and admin actions.'),
 ('a-wallets6','nav','s5','Admin','Payouts','Payouts · six wallets','Four or fewer wallets show as cards; five or more switch to a table with a total in LKR.'),
 ('a-payouts','nav','s3','Admin','Payouts','Payouts · review and release','Review, release, scheduled for Tue/Fri, sent. Wallets show what is held per currency and what is owed. The full ledger is not designed yet.'),
 # traveller
 ('t-pricelines','d6','e5','Traveller','Book','Price lines by pricing type','Answer to Akila (WhatsApp, 6 Dec): per person, age prices, private group, and group with extra guests.'),
 ('t-refund','v3','t1','Traveller','Cancel','Request a refund','Asks the traveller to request here, not through their bank (chargebacks).'),
 ('t-checkout','v3','t2','Traveller','Book','Checkout · request to book','Card charged only when the host accepts. Pay later shows the exact charge date.'),
]
CODES={'p-today':'P1.1','p-today-ph':'P1.2','p-today-load':'P1.3','p-today-empty':'P1.4','p-states-ph':'P1.5','p-bookings':'P2.1','p-decline':'P2.2','p-request-ph':'P2.3','p-bookings-empty':'P2.4','p-bookings-ph':'P2.7','p-guest-sheet':'P2.8','p-referral':'P2.10','p-money-home-ph':'P8.8','p-type':'P7.3','p-menus':'P7.4','p-upcoming':'P8.7','a-wallets6':'A6.2','a-finance':'A1.3','p-more-ph':'P1.7','p-messages':'P6.1','p-statements':'P8.3','p-statement-pdf':'P8.6','p-statement-pdf2':'P8.6','p-remit':'P8.9','p-invoice':'P8.10','a-booking':'A8.1','t-pricelines':'T0.2','a-refunds':'A2.1','a-waiting':'A3.1','a-bulk':'A3.2','a-policy':'A4.1','a-auto':'A5.1','p-booking':'P2.5','p-booking-ph':'P2.6','p-help':'P3.1','p-cancel':'P3.2','p-cancel-48':'P3.3','p-cancel-sent':'P3.4','p-cancel-day':'P3.5','p-refunds':'P4.1','p-refunds-prog':'P4.2','p-refunds-closed':'P4.3','p-refunds-ph':'P4.4','p-refunds-closed-ph':'P4.5','p-refunds-empty':'P4.6','p-talk':'P5.1','p-reply':'P5.2','p-reply-date':'P5.3','p-reply-sent':'P5.6','p-reply-ph':'P5.9','p-reply-sent-ph':'P5.11','p-messages':'P6.1','p-listings':'P7.1','p-policy':'P7.2','p-money':'P8.1','p-money-ph':'P8.2','p-statements':'P8.3','p-bank':'P8.4','p-account':'P9.1','a-overview':'A1.1','a-overview-load':'A1.2','a-refunds':'A2.1','a-decide':'A2.2','a-decide-side':'A2.3','a-waiting':'A3.1','a-bulk':'A3.2','a-policy':'A4.1','a-auto':'A5.1','a-payouts':'A6.1','a-refunds-ph':'A7.1','a-decide-ph':'A7.2','t-refund':'T4.3','t-checkout':'T2.3'}
S=[(k,src,fid,u,a,(CODES[k]+' · '+t) if k in CODES else t,n) for k,src,fid,u,a,t,n in S]
LIVE=[('t-listing','Traveller','Book','Listing (working prototype)','../../ceylon-milestone-2/Ceylon-Listing.html','The real traveller prototype from Milestone 2 with the cancellation policy shown as dates.'),
      ('t-checkout-live','Traveller','Book','Checkout (working prototype)','../../ceylon-milestone-2/Ceylon-Checkout.html','Pay later shows the exact charge date. Figma: T1 and T2.'),
      ('t-confirm','Traveller','Book','Confirmation (working prototype)','../../ceylon-milestone-2/Ceylon-Confirmation.html',''),
      ('t-dash','Traveller','Cancel','Traveller dashboard (working prototype)','../../ceylon-traveller-dashboard/Ceylon-Traveller-Dashboard.html','Cancel, request a refund and track it.')]
PT={'Today':'p-today','Bookings':'p-bookings','Refunds':'p-refunds','Messages':'p-messages','Listings':'p-listings','Money':'p-money','Account':'p-account','Earnings and payouts':'p-money'}
AT={'Bookings':'a-booking','Finance':'a-finance','Overview':'a-overview','Refunds and cancellations':'a-refunds','Payouts':'a-payouts','Policies':'a-policy'}
R={
 'p-today':{'Reply to Daniel':'p-talk','Reply to Aisha':'p-refunds','Accept or decline':'p-bookings','Reply':'p-messages','See the payout':'p-money','All bookings':'p-bookings','Look at Thu 24 Sep':'p-cancel-day'},
 'p-today-ph':{'Reply':'p-refunds-ph'},
 'p-today-empty':{"See tomorrow's trip":'p-booking','All bookings':'p-bookings'},
 'p-side':{'Reply to Daniel':'p-talk','Accept or decline':'p-bookings','Reply to Aisha':'p-refunds','Reply to Emma':'p-messages'},
 'p-bookings':{'Decline':'p-decline','Accept':'p-booking','Emma Walsh':'p-booking'},
 'p-decline':{'Back':'p-bookings','Decline and suggest Sat 3 Oct':'p-bookings'},
 'p-request-ph':{'Decline':'p-decline','Accept booking':'p-booking-ph'},
 'p-booking':{'Guest sheet':'p-guest-sheet',"Can't run this booking?":'p-help','Cancel booking':'p-help','Message Emma':'p-messages','Offer Emma another date':'p-help','Change pickup, guide or vehicle':'p-help'},
 'p-booking-ph':{'Message Emma':'p-messages'},
 'p-booking-actions-ph':{"Can't run this booking?":'p-help','Message Emma':'p-messages'},
 'p-help':{'Cancel a day':'p-cancel-day','Contact us':'p-cancel','Message':'p-messages','Offer dates':'p-booking'},
 'p-cancel':{'Send to our team to cancel':'p-cancel-sent','Keep the booking':'p-booking'},
 'p-cancel-48':{'Back to the booking':'p-booking'},
 'p-cancel-sent':{'Back to bookings':'p-bookings','Withdraw my request':'p-booking'},
 'p-cancel-day':{'Keep the trips':'p-help'},
 'p-refunds':{'Reply to Daniel':'p-talk','Reply to Aisha':'p-reply','Open and reply':'p-reply','In progress':'p-refunds-prog','Closed':'p-refunds-closed'},
 'p-refunds-prog':{'Needs your reply':'p-refunds','Closed':'p-refunds-closed'},
 'p-refunds-closed':{'Needs your reply':'p-refunds','In progress':'p-refunds-prog','See statement':'p-statements'},
 'p-refunds-ph':{'Reply to Daniel':'p-reply-ph','Reply to Aisha':'p-reply-ph'},
 'p-refunds-empty':{'See history':'p-refunds-closed'},
 'p-talk':{'Message Daniel':'p-messages'},
 'p-reply':{'Send reply to our team':'p-reply-sent'},
 'p-reply-date':{'Offer Sat 26 Sep to Daniel':'p-reply-sent'},
 'p-reply-ph':{'Send reply':'p-reply-sent-ph'},
 'p-messages':{'Open booking':'p-booking'},
 'p-listings':{'New listing':'p-type'},
 'p-type':{'Start an experience':'p-policy','Cancel':'p-listings'},
 'p-money':{'Oct':'p-upcoming'},
 'p-upcoming':{'Back to recent payouts':'p-money'},
 'p-money-home-ph':{'Fri 25 Sep':'p-money-ph'},
 'p-more-ph':{'Listings':'p-listings','Money':'p-money-home-ph','Account and bank':'p-account'},
 'p-bookings-ph':{'Accept':'p-booking-ph','Decline':'p-decline'},
 'a-overview':{'Owed to partners':'a-finance','Refunded to travellers':'a-finance','Payouts':'a-payouts','All 7':'a-refunds','Open':'a-refunds','Sofia Ricci':'a-waiting','Emma Walsh':'a-decide'},
 'p-statements':{'PDF':'p-statement-pdf','Payouts':'p-money'},
 'p-statement-pdf':{},
 'a-booking':{'Refund Emma':'a-refunds'},
 'a-waiting':{'To decide':'a-refunds','Checks':'a-auto'},
 'a-auto':{'To decide':'a-refunds','With partners':'a-waiting'},
 'a-refunds':{'With partners':'a-waiting','Checks':'a-auto','Decline':'a-decide-side','Refund USD 192.00 and tell both':'a-overview','Review 2':'a-bulk'},
 'a-decide':{'Refund USD 170.24 and tell both':'a-refunds'},
 'a-refunds-ph':{'Review':'a-decide-ph'},
 'a-decide-ph':{'Refund USD 192.00':'a-refunds-ph'},
 'a-payouts':{'Overview':'a-overview'},
 'a-finance':{'Open Payouts':'a-payouts','Payouts':'a-payouts'},
 't-refund':{'Message the host first':'t-dash','Continue':'t-dash'},
}
for k,src,fid,user,*_ in S:
    r=R.setdefault(k,{})
    if user=='Partner' and src not in('nav',) and not k.endswith('-ph'):
        for a,b in PT.items(): r.setdefault(a,b)
    if src=='nav' and user=='Partner':
        for a,b in PT.items(): r.setdefault(a,b)
    if user=='Admin' and src in('nav','st','a2','d6'):
        for a,b in AT.items(): r.setdefault(a,b)
    if k.endswith('-ph') and user=='Partner':
        for a,b in {'Today':'p-today-ph','Refunds':'p-refunds-ph','Bookings':'p-bookings-ph','Messages':'p-messages','More':'p-more-ph'}.items(): r.setdefault(a,b)
# write screens
tot=0
for k,src,fid,user,area,title,note in S:
    head,pre,fr,fonts,css=load(src)
    dk='<style>'+darkify(css)+'''
.dk .btn.d{background:var(--ink)!important;border-color:var(--ink)!important;color:var(--on-ink)!important}.dk .btn.p{background:var(--pri)!important;border-color:var(--pri)!important;color:#fff!important}
.phone.dk{background:var(--page)!important}.phone.dk .phd,.phone.dk .tb,.phone.dk .pgh{background:var(--sf)!important;border-color:var(--line)}.phone.dk .sb{color:var(--ink);background:var(--page)}
.dk .me{background:var(--tray);color:var(--ink)}.dk img{filter:brightness(.92)}
</style>'''
    h=head.replace('<head>','<head><link rel="stylesheet" href="../assets/fonts.css"><link rel="stylesheet" href="../assets/dark-tokens.css">',1)
    page=h+dk+'<style>html,body{margin:0!important;padding:0!important;background:transparent!important;min-width:0!important;width:auto!important}body{display:block}.fig-frame{margin:0!important}.proto-hot{outline:2px solid #F15623!important;outline-offset:2px;border-radius:6px;cursor:pointer}</style></head><body>'+pre+fr[fid]+'<script>'+SCREEN_JS+'</script></body></html>'
    open(f'{OUT}/screens/{k}.html','w').write(page);tot+=len(page)
data=[dict(key=k,user=u,area=a,title=t,note=n,src=f'screens/{k}.html',phone=k.endswith('-ph') or fid in('z13','z14','r5','r6','b5','k2','m2','e6','a7','a8','m1','m3','c2') and src in('dash','v3','bk','m2','st','ad','pc') and (fid not in('m1','m3') or src=='pc') and (fid!='m1' or src=='pc'),routes=R.get(k,{})) for k,src,fid,u,a,t,n in S]
for d,(k,src,fid,*_) in zip(data,S):
    d['phone']=k.endswith('-ph') or k in('p-states-ph',)
for k,u,a,t,src,n in LIVE: data.append(dict(key=k,user=u,area=a,title=t,note=n,src=src,live=True,phone=False,routes={}))
FLOWS=[
 ('Partner · refund request',['p-today','p-talk','p-messages','p-refunds','p-reply','p-reply-sent','p-refunds-closed']),
 ('Partner · new booking request',['p-today','p-bookings','p-decline','p-booking']),
 ('Partner · cancel an accepted booking (hard to reach)',['p-booking','p-help','p-cancel','p-cancel-sent']),
 ('Partner · money',['p-today','p-money','p-statements','p-statement-pdf','p-statement-pdf2','p-remit','p-invoice','p-bank']),
 ('Admin · decide a refund',['a-overview','a-refunds','a-decide','a-waiting']),
 ('Admin · payouts',['a-overview','a-payouts']),
 ('Admin · a booking',['a-overview','a-booking','a-refunds']),
 ('Traveller · book and pay later',['t-listing','t-checkout-live','t-checkout','t-confirm']),
 ('Traveller · cancel or ask for a refund',['t-dash','t-refund']),
]
open(OUT+'/assets/screens.js','w').write('window.SCREENS='+json.dumps(data,ensure_ascii=False,indent=0)+';\nwindow.FLOWS='+json.dumps(FLOWS,ensure_ascii=False)+';\n')
print('screens',len(S),'MB',round(tot/1e6,1))
