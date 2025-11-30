# 导入requests库，用于发送HTTP请求
import requests
# 导入BeautifulSoup库，用于解析HTML文档
from bs4 import BeautifulSoup
# 导入re库，用于正则表达式操作
import re

# 定义请求头，模拟浏览器访问
headers = {
    # 设置User-Agent，表明客户端身份
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36"
}

# 循环遍历豆瓣Top250的10个页面
for start_num in range(0, 250, 25):
    # 发送GET请求，获取页面内容
    response = requests.get(f"https://movie.douban.com/top250?start={start_num}", headers=headers)
    # 获取页面的HTML文本
    html = response.text
    # 使用BeautifulSoup解析HTML
    soup = BeautifulSoup(html, "html.parser")
    
    # 查找所有的电影条目
    movie_items = soup.find_all("div", class_="item")
    
    # 遍历每个电影条目
    for item in movie_items:
        # 查找并获取电影标题
        title = item.find("span", class_="title").text
        
        # 查找电影信息的段落
        info_p = item.find("p")
        # 获取段落的文本内容，并用换行符分隔
        info = info_p.get_text(separator='\n') if info_p else ""
        # 将文本内容按行分割，并去除首尾空格
        lines = [line.strip() for line in info.split('\n') if line.strip()]

        # 初始化导演和年份为"N/A"
        director = "N/A"
        year = "N/A"

        # 如果存在文本行
        if len(lines) > 0:
            # 获取第一行，即导演信息行
            director_line = lines[0]
            # 使用正则表达式匹配导演信息
            director_match = re.search(r"导演: (.*?)(?=\s{2,}|$)", director_line)
            # 如果匹配成功
            if director_match:
                # 提取导演信息
                director = director_match.group(1).strip()

        # 如果存在第二行
        if len(lines) > 1:
            # 获取第二行，即详细信息行
            details_line = lines[1]
            # 使用正则表达式匹配年份
            year_match = re.search(r"(\d{4})", details_line)
            # 如果匹配成功
            if year_match:
                # 提取年份
                year = year_match.group(1)
        
        # 查找并获取电影评分
        rating = item.find("span", class_="rating_num").text
        
        # 打印电影标题
        print(f"标题: {title}")
        # 打印上映时间
        print(f"上映时间: {year}")
        # 打印导演
        print(f"导演: {director}")
        # 打印评分
        print(f"评分: {rating}")
        # 打印分隔线
        print("-" * 20)
