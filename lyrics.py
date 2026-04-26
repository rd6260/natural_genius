import sys
import requests
from bs4 import BeautifulSoup, Tag, NavigableString

import search


def fetch_lyrics(URL):
    result = requests.get(URL)
    soup = BeautifulSoup(result.text, 'html.parser')

    lyrics_body = soup.find_all(attrs={"class": "Lyrics__Container-sc-c1895f55-1 fYBzEj"})

    lyrics = ""

    for container in lyrics_body:
        # Remove header (your original)
        header = container.find(attrs={"class": "LyricsHeader__Container-sc-347d044d-1 gPVEFK"})
        if header:
            header.decompose()
        
        # Remove hidden spans
        for hidden in container.find_all('span', style=lambda s: s and 'opacity:0' in s):
            hidden.decompose()

        for node in container.descendants:
            if isinstance(node, NavigableString):
                text = node.strip()
                if text:
                    lyrics += text
                    # print(text, end='')
            elif isinstance(node, Tag) and node.name == 'br':
                lyrics += "\n"
                # print()

    # print('\n')
    return lyrics

def main():
    if len(sys.argv) < 2:
        print('Usage: python google_search.py "your search query"')
        sys.exit(1)
 
    query = " ".join(sys.argv[1:])
 
    genius_url = search.ddg_search(query)
    lyrics = fetch_lyrics(genius_url)
    print(lyrics)
 
 
 
 
if __name__ == "__main__":
    main()

