import cloudscraper

scraper = cloudscraper.create_scraper()
url = 'https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4577837'
try:
    resp = scraper.get(url, timeout=30)
    print('Status:', resp.status_code)
    print('Content length:', len(resp.text))
    # 检查是否包含 PDF 链接
    if 'PDF' in resp.text:
        print('PDF keyword found')
    # 保存 HTML 以供检查
    with open('test_ssrn.html', 'w', encoding='utf-8') as f:
        f.write(resp.text)
    print('HTML saved')
except Exception as e:
    print('Error:', e)