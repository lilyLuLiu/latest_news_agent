import requests
from bs4 import BeautifulSoup
from typing import List, Dict

def get_top_hacker_news(top_n: int = 5) -> List[Dict[str, str]]:
    """
    抓取 Hacker News 首页，返回评分最高的 N 个条目，包含站外链接和站内链接。

    Args:
        top_n (int): 要返回的条目数量，默认为 5。

    Returns:
        List[Dict[str, str]]: 每个字典包含:
            - 'title': 新闻标题
            - 'external_link': 站外链接（原始来源）
            - 'hn_link': 站内话题链接 (https://news.ycombinator.com/item?id=xxx)
            - 'points': 分数（整数）
    """
    url = "https://news.ycombinator.com/news"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"请求失败: {e}")
        return []

    soup = BeautifulSoup(response.text, "html.parser")
    articles = []

    # 查找所有 class="athing" 的条目行
    for row in soup.find_all("tr", class_="athing"):
        # 1. 获取 item_id（用于构造站内链接）
        item_id = row.get("id")
        if not item_id:
            continue
        hn_link = f"https://news.ycombinator.com/item?id={item_id}"

        # 2. 提取标题和站外链接
        titleline = row.find("span", class_="titleline")
        if not titleline:
            continue
        link_tag = titleline.find("a")
        if not link_tag:
            continue

        title = link_tag.get_text(strip=True)
        external_link = link_tag.get("href")

        # 处理站外链接（补全相对路径，但通常都是绝对路径）
        if external_link and external_link.startswith("item?id="):
            # 如果链接本身就是站内链接，说明是"求职"或"YC"内部页面，仍然保留
            external_link = f"https://news.ycombinator.com/{external_link}"
        elif external_link and not external_link.startswith("http"):
            # 补全相对路径
            external_link = f"https://news.ycombinator.com/{external_link}"

        # 3. 提取分数（在相邻的 tr 中）
        score_row = row.find_next_sibling("tr")
        points = 0
        if score_row:
            score_span = score_row.find("span", class_="score")
            if score_span:
                score_text = score_span.get_text(strip=True)  # 如 "344 points"
                # 提取数字部分
                parts = score_text.split()
                if parts:
                    try:
                        points = int(parts[0])
                    except ValueError:
                        points = 0

        articles.append({
            "title": title,
            "external_link": external_link,
            "hn_link": hn_link,
            "points": points
        })

    # 按分数降序排序，取前 N 个
    articles.sort(key=lambda x: x["points"], reverse=True)
    return articles[:top_n]


# 使用示例
if __name__ == "__main__":
    top_articles = get_top_hacker_news(5)
    for i, article in enumerate(top_articles, 1):
        print(f"{i}. {article['title']}")
        print(f"   站外链接: {article['external_link']}")
        print(f"   站内链接: {article['hn_link']}")
        print(f"   分数: {article['points']} points\n")