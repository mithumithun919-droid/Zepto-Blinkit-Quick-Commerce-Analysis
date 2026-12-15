import unittest
from app import app
from fastapi.testclient import TestClient
from analytics import DATA, dashboard

class ProjectTests(unittest.TestCase):
    def setUp(self): self.client=TestClient(app)
    def test_source(self):
        self.assertEqual(len(DATA),2400)
        self.assertEqual(len(DATA[0]),23)
        self.assertEqual(len({r['Order_ID'] for r in DATA}),2400)
    def test_sales(self):
        d=self.client.get('/api/dashboard/sales').json()
        self.assertEqual(d['kpis'][0]['value'],2400)
        self.assertAlmostEqual(d['kpis'][1]['value'],560627.30,2)
        self.assertAlmostEqual(d['kpis'][3]['value'],262248.55,2)
        self.assertEqual(len(d['charts']),4)
    def test_delivery(self):
        d=dashboard('delivery',{})
        self.assertAlmostEqual(d['kpis'][1]['value'],1344/2274*100,3)
        self.assertEqual(d['kpis'][2]['value'],5.25)
    def test_category_august(self):
        d=dashboard('category',{'Month':'Aug'})
        self.assertAlmostEqual(d['kpis'][0]['value'],51275.60,2)
        self.assertEqual(d['kpis'][1]['value'],437)
    def test_filters(self):
        d=self.client.get('/api/dashboard/sales?Platform=Zepto&City=Delhi').json()
        self.assertEqual(d['count'],sum(r['Platform']=='Zepto' and r['City']=='Delhi' for r in DATA))
        self.assertEqual(d['kpis'][4]['value'],0)
        self.assertEqual(self.client.get('/api/dashboard/sales?Platform=wrong').status_code,400)
    def test_routes(self):
        for p in ('/','/health','/api/meta','/api/dashboard/customer','/api/orders','/api/export','/download/workbook','/download/clean-data'):
            r=self.client.get(p);self.assertEqual(r.status_code,200,p);r.close()
        self.assertEqual(len(self.client.get('/api/orders').json()['rows']),25)
        self.assertEqual(self.client.get('/api/dashboard/nope').status_code,404)

if __name__=='__main__':unittest.main()
