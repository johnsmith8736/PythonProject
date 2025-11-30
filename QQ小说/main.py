import requests
from bs4 import BeautifulSoup
import os

headers = {
'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36'
}

for page in range(1, 6):
    print('正在下载第'+str(page)+'页...')
    response = requests.get(f'https://book.qq.com/book-cate/0-0-0-1-0-0-0-{page}', headers=headers)
    soup = BeautifulSoup(response.text, 'lxml')
    bid_divs = soup.select('div.book-large.rank-book')
    for div in bid_divs:
        bid = div['mulan-bid']
        print('开始下载' + str(bid))
        if not os.path.exists(bid):
            os.mkdir(bid)

            params = {
                'bid': str(bid)
            }

        response = requests.get(f'https://book.qq.com/api/book/detail/chapters', headers=headers, params=params)
        for info in response.json()['data']:
            cid = info['cid']
            chaptername = info['chapterName']
            response = requests.get(f'https://book.qq.com/book-read/56465611/{cid}', headers=headers)
            soup = BeautifulSoup(response.text, 'lxml')
            elements = soup.select('div#article p')
            with open(f"./{bid}/{chaptername}.txt", "w", encoding="utf-8") as f:
                for element in elements:
                    f.write(element.text)
            print('已下载'+ chaptername)







