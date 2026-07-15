import requests
from bs4 import BeautifulSoup
from typing import List, Dict

def get_all_trending_python() -> List[Dict[str, str]]:
    """
    抓取 GitHub Trending Python 页面，返回所有热门仓库（包含 Star 数量）。

    Returns:
        List[Dict[str, str]]: 每个字典包含:
            - 'title': 仓库标题（如 "bradautomates / claude-video"）
            - 'description': 仓库介绍
            - 'link': 仓库链接
            - 'stars': Star 数量（整数）
    """
    url = "https://github.com/trending/python?since=weekly"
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
    repos = []

    # 每个仓库在 <article class="Box-row"> 中
    for article in soup.find_all("article", class_="Box-row"):
        # 1. 提取标题和链接
        h2 = article.find("h2", class_="h3")
        if not h2:
            continue
        a_tag = h2.find("a")
        if not a_tag:
            continue

        title = a_tag.get_text(strip=True)
        link = a_tag.get("href")
        if link and not link.startswith("http"):
            link = f"https://github.com{link}"

        # 2. 提取介绍
        desc_p = article.find("p", class_="col-9")
        description = desc_p.get_text(strip=True) if desc_p else ""

        # 3. 提取 Star 数量
        # Star 数量通常位于包含 "/stargazers" 的 <a> 标签中
        stars = 0
        star_tag = article.find("a", href=lambda x: x and "/stargazers" in x)
        if star_tag:
            star_text = star_tag.get_text(strip=True)
            # 移除 "stars" 和逗号，如 "1,234 stars" -> "1234"
            # 或者只有数字，如 "1,234"
            # 取第一个词的数字部分
            if star_text:
                # 提取数字和逗号
                import re
                match = re.search(r'[\d,]+', star_text)
                if match:
                    stars_str = match.group().replace(',', '')
                    try:
                        stars = int(stars_str)
                    except ValueError:
                        stars = 0

        repos.append({
            "title": title,
            "description": description,
            "link": link,
            "stars": stars
        })

    return repos


# 使用示例
if __name__ == "__main__":
    all_repos = get_all_trending_python()
    print(f"共抓取到 {len(all_repos)} 个仓库\n")

    # 按 Star 数量降序排序（可选）
    all_repos.sort(key=lambda x: x["stars"], reverse=True)

    # 打印前 5 个
    print("Top 5 by Stars:")
    for i, repo in enumerate(all_repos, 1):
        print(f"{i}. {repo['title']}")
        print(f"   介绍: {repo['description']}")
        print(f"   链接: {repo['link']}")
        print(f"   ⭐ Stars: {repo['stars']}\n")

    # 如要查看全部，可取消注释
    # for i, repo in enumerate(all_repos, 1):
    #     print(f"{i}. {repo['title']} - ⭐{repo['stars']}")