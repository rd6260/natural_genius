import requests
from bs4 import BeautifulSoup


def ddg_search(query):
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/124.0.0.0 Safari/537.36"
        )
    }
    params = {"q": query + ' lyrics', "kl": "us-en"}
    response = requests.get("https://html.duckduckgo.com/html/", headers=headers, params=params)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")


    for a in soup.select("a.result__url"):
        url = a.get_text()
        url = url.strip()
        if "genius.com/" in url:
            return f"https://{url}"



