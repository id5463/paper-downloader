import re
import sys

with open('Tibet_References_GOST_Parallel.tex', 'r', encoding='utf-8') as f:
    content = f.read()

# 匹配 \url{...} 模式
url_pattern = r'\\url\{([^}]+)\}'
urls = re.findall(url_pattern, content)

arxiv_urls = []
ssrn_urls = []

for url in urls:
    if 'arxiv.org' in url.lower():
        arxiv_urls.append(url)
    elif 'ssrn.com' in url.lower():
        ssrn_urls.append(url)

print('arXiv URLs:')
for u in arxiv_urls:
    print(u)
print('\nSSRN URLs:')
for u in ssrn_urls:
    print(u)

# 保存到文件以便后续使用
with open('arxiv_urls.txt', 'w', encoding='utf-8') as f:
    for u in arxiv_urls:
        f.write(u + '\n')
with open('ssrn_urls.txt', 'w', encoding='utf-8') as f:
    for u in ssrn_urls:
        f.write(u + '\n')

print(f'\nTotal arXiv: {len(arxiv_urls)}, SSRN: {len(ssrn_urls)}')