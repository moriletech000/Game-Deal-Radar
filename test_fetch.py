import sys
sys.path.append(r'C:/Users/USER/Documents/My codes/Claude/Scrape game')

from app import fetch_deals

if __name__ == '__main__':
    try:
        deals = fetch_deals(min_price=0, max_price=1000, target_deals=120)
        print('Fetched', len(deals), 'deals')
        for d in deals[:5]:
            print(f"- {d['title']} | Sale: ${d['sale_price']:.2f} | Normal: ${d['normal_price']:.2f} | Savings: {d['savings']:.1f}%")
    except Exception as e:
        import traceback; traceback.print_exc()
