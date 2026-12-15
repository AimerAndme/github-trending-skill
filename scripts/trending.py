#!/usr/bin/env python3
"""Fetch GitHub Trending and print Markdown to stdout. Zero dependencies.

Usage: trending.py [daily|weekly|monthly] [lang1,lang2,...] [--spoken zh] [--limit N]
"""
import html, re, sys, urllib.parse, urllib.request

ALIASES = {
    "c++": "c++", "cpp": "c++", "c#": "c#", "csharp": "c#", "cs": "c#",
    "js": "javascript", "ts": "typescript", "py": "python", "golang": "go",
    "rs": "rust", "kt": "kotlin", "rb": "ruby", "sh": "shell", "bash": "shell",
    "objc": "objective-c", "f#": "f#", "vue": "vue", "jupyter": "jupyter-notebook",
    "ipynb": "jupyter-notebook",
}
SPOKEN = {"中文": "zh", "chinese": "zh", "英文": "en", "english": "en", "日文": "ja", "japanese": "ja"}


def norm_lang(l):
    l = l.strip().lower()
    l = ALIASES.get(l, l).replace(" ", "-")
    return urllib.parse.quote(l, safe="-")


def clean(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def fetch(since, lang, spoken, limit):
    q = {"since": since}
    if spoken:
        q["spoken_language_code"] = spoken
    url = f"https://github.com/trending{'/' + lang if lang else ''}?{urllib.parse.urlencode(q)}"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    page = urllib.request.urlopen(req, timeout=20).read().decode("utf-8")
    title = urllib.parse.unquote(lang) or "all languages"
    print(f"## GitHub Trending · {since} · {title}{' · spoken=' + spoken if spoken else ''}\n")
    rows = page.split('<article class="Box-row')[1:limit + 1]
    if not rows:
        print("_No repositories found (check language name)._\n")
        return
    print("| # | Repo | Lang | Stars | New | Description |\n|---|---|---|---|---|---|")
    for n, art in enumerate(rows, 1):
        repo = re.search(r'<h2.*?href="/([^"]+)"', art, re.S).group(1)
        desc = re.search(r'<p class="col-9[^"]*">(.*?)</p>', art, re.S)
        lg = re.search(r'itemprop="programmingLanguage">(.*?)<', art)
        stars = re.search(r'href="/[^"]+/stargazers"[^>]*>(.*?)</a>', art, re.S)
        new = re.search(r'([\d,]+) stars? (today|this week|this month)', art)
        d = clean(desc.group(1)).replace("|", "\\|") if desc else ""
        print(f"| {n} | [{repo}](https://github.com/{repo}) | {lg.group(1) if lg else ''} | "
              f"{clean(stars.group(1)) if stars else ''} | {new.group(1) if new else ''} | {d} |")
    print()


def main():
    args = sys.argv[1:]
    opts = {"--limit": "25", "--spoken": ""}
    for k in opts:
        if k in args:
            i = args.index(k); opts[k] = args[i + 1]; del args[i:i + 2]
    since = args[0] if args else "daily"
    langs = [norm_lang(l) for l in args[1].split(",") if l.strip()] if len(args) > 1 else [""]
    spoken = SPOKEN.get(opts["--spoken"].lower(), opts["--spoken"])
    for lang in langs:
        fetch(since, lang, spoken, int(opts["--limit"]))


if __name__ == "__main__":
    main()
