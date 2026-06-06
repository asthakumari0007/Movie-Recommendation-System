import urllib.request
import re
import sys

def get_poster(title):
    try:
        url = f"https://html.duckduckgo.com/html/?q={urllib.parse.quote(title + ' movie poster')}"
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        html = urllib.request.urlopen(req).read().decode('utf-8')
        match = re.search(r'img class="result__image" src="([^"]+)"', html)
        if match:
            # DDG proxy url looks like //external-content.duckduckgo.com/...
            return "https:" + match.group(1)
    except Exception as e:
        pass
    return None

if __name__ == '__main__':
    print(get_poster(sys.argv[1]))
