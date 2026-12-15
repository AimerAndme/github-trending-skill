#!/usr/bin/env python3
"""Fetch GitHub Trending and print Markdown to stdout. Zero dependencies.

Usage: trending.py [daily|weekly|monthly] [language] [--limit N]
"""
import html, re, sys, urllib.request

def main():
    args = [a for a in sys.argv[1:]]
    limit = 25
    if "--limit" in args:
        i = args.index("--limit"); limit = int(args[i + 1]); del args[i:i + 2]
    since = args[0] if args else "daily"
    lang = args[1] if len(args) > 1 else ""
    url = f"https://github.com/trending/{lang}?since={since}".replace("trending/?", "trending?")
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    page = urllib.request.urlopen(req, timeout=20).read().decode("utf-8")

    def clean(s):
        return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()

    print(f"# GitHub Trending ({since}{', ' + lang if lang else ''})\n")
    print("| # | Repo | Lang | Stars | New | Description |\n|---|---|---|---|---|---|")
    for n, art in enumerate(page.split('<article class="Box-row')[1:limit + 1], 1):
        repo = re.search(r'<h2.*?href="/([^"]+)"', art, re.S).group(1)
        desc = re.search(r'<p class="col-9[^"]*">(.*?)</p>', art, re.S)
        lg = re.search(r'itemprop="programmingLanguage">(.*?)<', art)
        stars = re.search(r'href="/[^"]+/stargazers"[^>]*>(.*?)</a>', art, re.S)
        new = re.search(r'([\d,]+) stars? (today|this week|this month)', art)
        d = clean(desc.group(1)).replace("|", "\\|") if desc else ""
        print(f"| {n} | [{repo}](https://github.com/{repo}) | {lg.group(1) if lg else ''} | "
              f"{clean(stars.group(1)) if stars else ''} | {new.group(1) if new else ''} | {d} |")

if __name__ == "__main__":
    main()
