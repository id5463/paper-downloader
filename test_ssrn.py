import requests
import re

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
    'Accept-Language': 'en-US,en;q=0.5',
    'Accept-Encoding': 'gzip, deflate, br',
    'DNT': '1',
    'Connection': 'keep-alive',
    'Upgrade-Insecure-Requests': '1',
    'Sec-Fetch-Dest': 'document',
    'Sec-Fetch-Mode': 'navigate',
    'Sec-Fetch-Site': 'none',
    'Sec-Fetch-User': '?1',
}

session = requests.Session()
session.headers.update(headers)

url = 'https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4577837'
try:
    resp = session.get(url, timeout=10)
    print('Status:', resp.status_code)
    print('Headers:', resp.headers)
    # 打印前1000个字符
    print('Content preview:', resp.text[:1000])
except Exception as e:
    print('Error:', e)

# 尝试使用不同的URL
url2 = 'https://ssrn.com/abstract=4577837'
try:
    resp2 = session.get(url2, timeout=10)
    print('\nSecond URL status:', resp2.status_code)
    print('Content preview:', resp2.text[:1000])
except Exception as e:
    print('Second error:', e)