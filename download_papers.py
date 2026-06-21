import os
import re
import time
import requests
from bs4 import BeautifulSoup

# 创建保存目录
os.makedirs('papers', exist_ok=True)

def download_file(url, filename, headers=None):
    """下载文件并保存到本地"""
    if headers is None:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
    try:
        response = requests.get(url, headers=headers, stream=True, timeout=30)
        response.raise_for_status()
        with open(filename, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        print(f'下载成功: {filename}')
        return True
    except Exception as e:
        print(f'下载失败 {url}: {e}')
        return False

def extract_arxiv_id(url):
    """从arXiv URL提取paper ID"""
    # 匹配 arXiv abs URL 模式
    pattern = r'arxiv\.org/abs/([^/]+)'
    match = re.search(pattern, url)
    if match:
        return match.group(1)
    # 也可能是 pdf URL
    pattern = r'arxiv\.org/pdf/([^/]+)\.pdf'
    match = re.search(pattern, url)
    if match:
        return match.group(1)
    return None

def download_arxiv(url):
    """下载arXiv论文PDF"""
    paper_id = extract_arxiv_id(url)
    if not paper_id:
        print(f'无法从URL提取arXiv ID: {url}')
        return False
    # 构造PDF URL
    pdf_url = f'https://arxiv.org/pdf/{paper_id}.pdf'
    filename = os.path.join('papers', f'arXiv_{paper_id.replace("/", "_")}.pdf')
    return download_file(pdf_url, filename)

def extract_ssrn_id(url):
    """从SSRN URL提取abstract ID"""
    pattern = r'ssrn\.com/abstract=(\d+)'
    match = re.search(pattern, url)
    if match:
        return match.group(1)
    pattern = r'abstract_id=(\d+)'
    match = re.search(pattern, url)
    if match:
        return match.group(1)
    return None

def download_ssrn(url):
    """下载SSRN论文PDF"""
    abstract_id = extract_ssrn_id(url)
    if not abstract_id:
        print(f'无法从URL提取SSRN ID: {url}')
        return False
    
    # 尝试直接访问摘要页面并解析PDF链接
    # 使用 abstracts.ssrn.com 或 papers.ssrn.com
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.5',
        'Accept-Encoding': 'gzip, deflate, br',
        'DNT': '1',
        'Connection': 'keep-alive',
        'Upgrade-Insecure-Requests': '1',
    }
    
    # 尝试直接下载链接 (常见模式)
    direct_urls = [
        f'https://papers.ssrn.com/sol3/Delivery.cfm?abstractid={abstract_id}',
        f'https://papers.ssrn.com/sol3/papers.cfm?abstract_id={abstract_id}',
        f'https://ssrn.com/abstract={abstract_id}/download',
    ]
    
    for pdf_url in direct_urls:
        print(f'尝试直接链接: {pdf_url}')
        if download_file(pdf_url, os.path.join('papers', f'SSRN_{abstract_id}.pdf'), headers):
            return True
    
    # 如果直接链接不行，则解析HTML页面
    abstract_url = f'https://papers.ssrn.com/sol3/papers.cfm?abstract_id={abstract_id}'
    try:
        resp = requests.get(abstract_url, headers=headers, timeout=30)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.content, 'html.parser')
        
        # 寻找PDF下载链接
        pdf_link = None
        # 常见的SSRN下载按钮
        for a in soup.find_all('a', href=True):
            href = a['href']
            if 'Delivery.cfm' in href and abstract_id in href:
                pdf_link = href
                break
            if 'download' in href and abstract_id in href:
                pdf_link = href
                break
        
        if pdf_link:
            if not pdf_link.startswith('http'):
                pdf_link = 'https://papers.ssrn.com' + pdf_link
            return download_file(pdf_link, os.path.join('papers', f'SSRN_{abstract_id}.pdf'), headers)
        else:
            print(f'未找到PDF链接: {abstract_url}')
            return False
    except Exception as e:
        print(f'解析SSRN页面失败: {e}')
        return False

def main():
    # 读取arXiv URLs
    arxiv_urls = []
    if os.path.exists('arxiv_urls.txt'):
        with open('arxiv_urls.txt', 'r', encoding='utf-8') as f:
            arxiv_urls = [line.strip() for line in f if line.strip()]
    else:
        print('arxiv_urls.txt 不存在，请先运行 extract_links.py')
        return
    
    # 读取SSRN URLs
    ssrn_urls = []
    if os.path.exists('ssrn_urls.txt'):
        with open('ssrn_urls.txt', 'r', encoding='utf-8') as f:
            ssrn_urls = [line.strip() for line in f if line.strip()]
    else:
        print('ssrn_urls.txt 不存在，请先运行 extract_links.py')
        return
    
    print(f'准备下载 {len(arxiv_urls)} 篇arXiv论文和 {len(ssrn_urls)} 篇SSRN论文')
    
    # 下载arXiv
    for i, url in enumerate(arxiv_urls, 1):
        print(f'[{i}/{len(arxiv_urls)}] arXiv: {url}')
        download_arxiv(url)
        time.sleep(1)  # 礼貌性延迟
    
    # 下载SSRN
    for i, url in enumerate(ssrn_urls, 1):
        print(f'[{i}/{len(ssrn_urls)}] SSRN: {url}')
        download_ssrn(url)
        time.sleep(2)  # 更长的延迟
    
    print('下载任务完成。')

if __name__ == '__main__':
    main()