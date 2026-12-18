"""Run after starting Assignment 4: python smoke_test.py"""
import json, urllib.request, urllib.error
BASE='http://127.0.0.1:8000'
def request(path, method='GET', payload=None):
    data = None if payload is None else json.dumps(payload).encode()
    req=urllib.request.Request(BASE+path,data=data,method=method,headers={'Content-Type':'application/json'})
    try:
        with urllib.request.urlopen(req,timeout=5) as r: return r.status, r.read().decode()
    except urllib.error.HTTPError as e: return e.code, e.read().decode()

def main():
    s, _ = request('/'); assert s == 200, f'home failed: {s}'
    payload={'farmer_name':'Test Farmer','crop_name':'Test Maize','quantity_kg':40,'price_per_kg':20,'location':'Vadodara, Gujarat','buyer_type':'Wholesaler'}
    s, body=request('/api/crops','POST',payload); assert s == 201, f'create crop failed: {s} {body}'
    crop=json.loads(body); cid=crop['id']
    s,body=request('/api/orders','POST',{'crop_id':cid,'buyer_name':'Test Buyer Ltd','quantity_kg':5}); assert s == 201, f'order failed: {s} {body}'
    order=json.loads(body); assert order['total_price'] == 100, f'wrong total: {order}'
    s,body=request(f'/api/crops/{cid}'); assert s == 200 and json.loads(body)['quantity_kg'] == 35, f'stock not reduced: {body}'
    s,_=request('/api/orders','POST',{'crop_id':cid,'buyer_name':'Test Buyer Ltd','quantity_kg':999}); assert s == 400, f'oversell should return 400, got {s}'
    print('PASS: home, create listing, place order, total calculation, stock update, oversell protection')
if __name__=='__main__': main()
