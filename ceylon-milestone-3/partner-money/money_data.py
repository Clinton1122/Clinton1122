# Shared money data: rates (fixed at booking, estimates), payout Fri 25 Sep. LKR is always USD x 301.25 because cross rates come from USD.
R={'USD':1.0,'GBP':1/1.27,'EUR':1/1.17,'AUD':1/0.66}   # units of currency per 1 USD
LKR_PER_USD=301.25
SYM={'USD':'US$','GBP':'£','EUR':'€','AUD':'A$'}
def r2(x):return round(x+1e-9,2)
def lkr(usd):return r2(usd*LKR_PER_USD)
def cur(usd,c):return r2(usd*R[c])
def rate(c):return r2(LKR_PER_USD/R[c])      # LKR per 1 unit of c
def f(x,d=2):return f"{x:,.{d}f}"
# bookings in payout Fri 25 Sep (trips started Tue 22 to Thu 24); price, adults; partner side in USD
B=[('Olivia Chen','Sigiriya sunrise climb','Tue 22 Sep',2,280.00,'GBP','sigiriya'),
   ('Lena Fischer','Pidurangala sunset hike','Tue 22 Sep',4,200.00,'EUR','pidurangala'),
   ('Ravi Menon','Kandy temple and tea country','Tue 22 Sep',1,140.00,'USD','kandy-temple'),
   ('Hiro Sato','Sigiriya sunrise climb','Wed 23 Sep',2,280.00,'AUD','sigiriya'),
   ('Tom Becker','Sigiriya sunrise climb','Thu 24 Sep',2,280.00,'USD','sigiriya')]
def lines(price):
    vat=r2(price*.18);com=r2(price*.10);h=r2(vat*.0442);rec=r2(price+vat-com-h)
    return dict(price=price,vat=vat,com=com,h=h,rec=rec)
REF=[('Mark Silva','Galle Fort walk','Sat 12 Sep','USD',-26.80,'Our team refunded 50% on Mon 21 Sep, after you were paid on Tue 15 Sep','galle-fort')]
HELD=[('Daniel Okafor','Pidurangala sunset hike · Wed 23 Sep','Refund request, waiting for your reply'),('Aisha Khan','Kandy temple and tea country · Wed 23 Sep','Refund request, waiting for your reply'),('Mei Tanaka','Pidurangala sunset hike · Thu 24 Sep','Refund request, with our team')]
def by_currency():
    out={}
    for n,t,d,a,p,c,img in B:
        L=lines(p);out.setdefault(c,0);out[c]+=cur(L['rec'],c)
    for n,t,d,c,u,why,img in REF:out[c]=out.get(c,0)+cur(u,c)
    return {c:r2(v) for c,v in out.items()}
if __name__=='__main__':
    tot=0
    for c,v in by_currency().items():
        l=r2(v*rate(c));tot+=l;print(c,f(v),'rate',rate(c),'LKR',f(l))
    print('TOTAL LKR',f(r2(tot)))
    for n,t,d,a,p,c,img in B:L=lines(p);print(n,c,cur(L['rec'],c),L)
