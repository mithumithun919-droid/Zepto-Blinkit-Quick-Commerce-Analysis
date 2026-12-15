"""Pure Python analytics, calculated from the final Excel Clean_Data export."""
import csv
from pathlib import Path
from collections import Counter
from statistics import mean
ROOT = Path(__file__).resolve().parent
MONTHS = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
DAYS = 'Mon Tue Wed Thu Fri Sat Sun'.split()
PLATFORMS = ['Zepto', 'Blinkit']
BUCKETS = ['0-10 min', '11-15 min', '16-20 min', '20+ min']
SLOTS = ['Morning', 'Afternoon', 'Evening', 'Late Night']
NUMERIC = ['Quantity','Unit_Price','Discount_Pct','Gross_Value','Discount_Amt','Net_Revenue','Order_Hour','Promised_Time_Min','Delivery_Time_Min','On_Time','Customer_Rating']

def load_data(path=ROOT/'data'/'clean_data.csv'):
    with open(path, newline='', encoding='utf-8-sig') as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        for field in NUMERIC:
            row[field] = float(row[field]) if row[field] != '' else None
    return rows

DATA = load_data()
FILTERS = {'Platform':PLATFORMS,'City':sorted({r['City'] for r in DATA}),'Category':sorted({r['Category'] for r in DATA}),'Month':MONTHS}

def select(filters):
    return [r for r in DATA if all(not filters.get(k) or filters[k]=='All' or r[k]==filters[k] for k in FILTERS)]

def delivered(rows): return [r for r in rows if r['Order_Status']=='Delivered']
def total(rows,key): return round(sum(r[key] or 0 for r in rows),2)
def average(rows,key):
    vals=[r[key] for r in rows if r[key] is not None]
    return round(mean(vals),4) if vals else None
def ratio(a,b): return round(a/b*100,4) if b else None
def revenue(rows): return total(rows,'Net_Revenue')
def count(rows): return len(rows)
def ontime(rows): return ratio(total(delivered(rows),'On_Time'),len(delivered(rows)))
def discount_rate(rows): return ratio(total(delivered(rows),'Discount_Amt'),total(delivered(rows),'Gross_Value'))
def cancellation(rows): return ratio(sum(r['Order_Status']=='Cancelled' for r in rows),len(rows))
def partition(rows, key, value):return [r for r in rows if r[key]==value]

def grouped(rows,key,labels,fn,split=True):
    return {'labels':labels,'series':[{'name':p,'values':[fn(partition(partition(rows,key,label),'Platform',p)) for label in labels]} for p in PLATFORMS] if split else [{'name':'Total','values':[fn(partition(rows,key,label)) for label in labels]}]}
def chart(title,kind,data,unit='',wide=False):return dict(title=title,kind=kind,unit=unit,wide=wide,**data)
def kpi(label,value,unit='',detail=''):return dict(label=label,value=value,unit=unit,detail=detail)
def breakdown(rows,key,labels,fn):return {'labels':labels,'series':[{'name':'Total','values':[fn(partition(rows,key,x)) for x in labels]}]}

def dashboard(page,filters):
    rows=select(filters); d=delivered(rows); cities=FILTERS['City']; cats=FILTERS['Category']; rev=revenue(rows)
    byplatform=[revenue(partition(rows,'Platform',p)) for p in PLATFORMS]
    ratings=average(rows,'Customer_Rating'); catrevs=[revenue(partition(rows,'Category',c)) for c in cats]; top=cats[catrevs.index(max(catrevs))] if rev else None
    prod=sorted({r['Product'] for r in rows},key=lambda p:revenue(partition(rows,'Product',p)),reverse=True)[:10]
    if page=='sales':
        cards=[kpi('Total orders',len(rows),'','Orders placed'),kpi('Net revenue',rev,'₹','After discount'),kpi('Avg. order value',round(rev/len(d),2) if d else None,'₹','Per delivered order'),kpi('Zepto revenue',byplatform[0],'₹','Purple platform'),kpi('Blinkit revenue',byplatform[1],'₹','Yellow platform'),kpi('Discount given',total(d,'Discount_Amt'),'₹','Delivered orders')]
        charts=[chart('Monthly net revenue','line',grouped(rows,'Month',MONTHS,revenue),'₹'),chart('Revenue share by platform','donut',{'labels':PLATFORMS,'series':[{'name':'Revenue','values':byplatform}]},'₹'),chart('Net revenue by city','bar',grouped(rows,'City',cities,revenue),'₹'),chart('Orders by weekday','column',grouped(rows,'Weekday',DAYS,count))]
        insight=f'{PLATFORMS[byplatform.index(max(byplatform))]} leads net revenue in this selection.' if rev else 'No revenue for the selected filters.'
    elif page=='delivery':
        cards=[kpi('Average delivery time',average(d,'Delivery_Time_Min'),'min','Delivered orders'),kpi('On-time delivery',ontime(rows),'%','Delivered within promised time'),kpi('Cancellation rate',cancellation(rows),'%','Cancelled / placed')]
        charts=[chart('Orders by delivery-time band','column',grouped(d,'Delivery_Bucket',BUCKETS,count)),chart('On-time delivery by month','line',grouped(rows,'Month',MONTHS,ontime),'%'),chart('Average delivery time by city','bar',grouped(rows,'City',cities,lambda x:average(delivered(x),'Delivery_Time_Min')),'min',True)]
        insight=f'{len(d):,} of {len(rows):,} selected orders were delivered.'
    elif page=='category':
        cards=[kpi('Net revenue',rev,'₹','After discount'),kpi('Units sold',total(d,'Quantity'),'','Delivered units'),kpi('Top category',top,'','By net revenue')]
        charts=[chart('Net revenue by category','bar',grouped(rows,'Category',cats,revenue),'₹'),chart('Top 10 products by net revenue','bar',grouped(rows,'Product',prod,revenue,False),'₹'),chart('Discount rate by category','bar',grouped(rows,'Category',cats,discount_rate),'%'),chart('Units sold by category','bar',grouped(rows,'Category',cats,lambda x:total(delivered(x),'Quantity'),False))]
        insight=f'{top} is the highest-revenue category in this selection.' if top else 'No category revenue for this selection.'
    elif page=='customer':
        cards=[kpi('Average customer rating',ratings,'/ 5','Rated orders only'),kpi('Cancellation rate',cancellation(rows),'%','Cancelled / placed'),kpi('UPI share',ratio(sum(r['Payment_Mode']=='UPI' for r in rows),len(rows)),'%','Share of placed orders')]
        modes=['UPI','Credit Card','Debit Card','Cash on Delivery','Wallet','Unknown']
        charts=[chart('Orders by payment mode','donut',breakdown(rows,'Payment_Mode',modes,count)),chart('Customer rating distribution','column',{'labels':['1','2','3','4','5'],'series':[{'name':'Rated orders','values':[sum(r['Customer_Rating']==i for r in rows) for i in range(1,6)]}]}),chart('Orders by time slot','column',breakdown(rows,'Time_Slot',SLOTS,count),'',True)]
        peak=Counter(r['Time_Slot'] for r in rows).most_common(1); insight=f'{peak[0][0]} is the busiest time slot ({peak[0][1]:,} orders).' if peak else 'No orders for this selection.'
    else:raise ValueError('Unknown dashboard')
    return {'kpis':cards,'charts':charts,'count':len(rows),'insight':insight}
