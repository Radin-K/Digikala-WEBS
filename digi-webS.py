import requests
import json
import pandas as pd
URL = 'https://api.digikala.com/v1/search/?q=iphone&page=1&_rch=db340a7f7c4f'
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "en-US,en;q=0.9",
    "Referer": "https://www.digikala.com/search/?q=iphone",
    "Origin": "https://www.digikala.com",
    "Connection": "keep-alive"
}
session = requests.Session()
session.get('https://www.digikala.com')
res = session.get(URL, headers=headers)

res.raise_for_status()
data = res.json()
df = pd.DataFrame([{
    'title': data['data']['products'][i].get('title_fa', 'N/A'),
    'url': 'www.digikala.com' + data['data']['products'][i]['url']['uri'],
    'price': f"{data['data']['products'][i].get('default_variant', {}).get('price', {}).get('selling_price', 0):,}"
} for i in range(len(data['data']['products']))])
pd.set_option("display.max_columns", None)   # show all columns
pd.set_option("display.max_rows", None)      # show all rows
pd.set_option("display.max_colwidth", None)  # show full cell content
print(df.head())
# print(json.dumps(data['data']['products'][1], indent=4))
# ['id', 'title_fa', 'title_en', 'url', 'status', 'has_quick_view', 'data_layer', 'product_type', 'test_title_fa', 'test_title_en', 'digiplus', 'images', 'rating', 'default_variant', 'colors', 'platforms', 'has_fresh_touchpoint', 'second_default_variant', 'properties', 'badges'])
# for i in range(len(data['data']['products'])):
    # print(data['data']['products'][i]['title_fa'])
    # print('www.digikala.com' + data['data']['products'][i]['url']['uri'])
    # print(data['data']['products'][i]['default_variant']['price']['selling_price'])
# data['data']['products'][i]['title_fa']
# data['data']['products'][i]['url']['uri']
# data['data']['products'][i]['default_variant']['price']['selling_price']