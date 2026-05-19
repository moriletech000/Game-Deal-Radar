import sys
import os
sys.path.append(r'C:/Users/USER/Documents/My codes/Claude/Scrape game')

from app import app

with app.test_client() as client:
    resp = client.get('/')
    print('Status code:', resp.status_code)
    data = resp.get_data(as_text=True)
    # Print first 200 chars of response body
    print(data[:200])
