"""FastAPI web server. Start with python app.py."""
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import FileResponse, Response
from fastapi.staticfiles import StaticFiles
import csv, io, os
from analytics import DATA, FILTERS, ROOT, select, dashboard
app = FastAPI(title='Zepto vs Blinkit Analytics', version='1.0.0')
app.mount('/static',StaticFiles(directory=ROOT/'static'),name='static')
PAGES = ('sales','delivery','category','customer')

def filters(request):
    result={k:request.query_params.get(k,'All') for k in FILTERS}
    for k,v in result.items():
        if v!='All' and v not in FILTERS[k]:raise HTTPException(400,f'Invalid {k} filter')
    return result

@app.get('/')
def index():return FileResponse(ROOT/'templates'/'index.html',media_type='text/html')

@app.get('/api/meta')
def meta():return dict(filters=FILTERS,raw_count=2445,clean_count=len(DATA),columns=len(DATA[0]),year=2025)

@app.get('/api/dashboard/{page}')
def data(page:str,request:Request):
    if page not in PAGES:raise HTTPException(404,'Unknown dashboard')
    return dashboard(page,filters(request))

@app.get('/api/orders')
def orders(request:Request,q:str='',page:int=1):
    rows=select(filters(request)); q=q.strip().lower()[:100]
    if q:rows=[r for r in rows if any(q in str(r[k]).lower() for k in ('Order_ID','Product','City','Platform'))]
    page=max(1,page);size=25
    return dict(total=len(rows),page=page,size=size,rows=rows[(page-1)*size:page*size])

@app.get('/api/export')
def export(request:Request):
    rows=select(filters(request)); f=io.StringIO(); w=csv.DictWriter(f,fieldnames=list(DATA[0]));w.writeheader();w.writerows(rows)
    return Response(f.getvalue(),media_type='text/csv',headers={'Content-Disposition':'attachment; filename=filtered_orders.csv'})

@app.get('/download/workbook')
def workbook():return FileResponse(ROOT/'data'/'Zepto_Blinkit_Quick_Commerce_Analysis.xlsx',filename='Zepto_Blinkit_Quick_Commerce_Analysis.xlsx')

@app.get('/download/clean-data')
def clean():return FileResponse(ROOT/'data'/'clean_data.csv',filename='clean_data.csv')

@app.get('/health')
def health():return dict(status='ok',records=len(DATA))

if __name__=='__main__':
    import uvicorn
    uvicorn.run(app,host='127.0.0.1',port=int(os.environ.get('PORT','5000')))
