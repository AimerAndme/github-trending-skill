---
name: github-trending
description: 查看 GitHub Trending 热门仓库的日榜、周榜、月榜，可按编程语言筛选。用户提到"GitHub 热门/趋势/trending/日榜/周榜/月榜/最近火的开源项目"时使用。结果直接在对话中输出，不写本地文件。
---

# GitHub Trending

运行脚本（仅依赖 Python 3 标准库），输出 Markdown 表格到 stdout：

```bash
python3 <skill_dir>/scripts/trending.py [daily|weekly|monthly] [lang1,lang2,...] [--spoken zh] [--limit N]
```

- `daily`（默认）= 日榜，`weekly` = 周榜，`monthly` = 月榜
- 编程语言（可选）：逗号分隔多个语言，每个语言单独出一张表。支持别名：`py`、`js`、`ts`、`cpp`/`c++`、`c#`/`csharp`、`golang`、`rs`、`kt`、`jupyter` 等；其他语言用 GitHub 的小写写法（空格换成 `-`）
- `--spoken`（可选）：按 README 的自然语言过滤，如 `zh`/`中文`、`en`、`ja`
- `--limit` 默认 25（每种语言）
- 用户说"所有语言"或没指定时，不传语言参数

示例：
- `python3 scripts/trending.py weekly python --limit 10`
- `python3 scripts/trending.py daily py,ts,rust --limit 5`
- `python3 scripts/trending.py monthly --spoken zh` → 月榜、所有编程语言、中文项目（不指定编程语言时，--spoken 放在后面即可）

## 输出要求

1. 把表格结果直接展示给用户（可翻译描述为中文）。
2. 末尾用 2-4 句话总结趋势：热门方向（如 AI Agent、LLM 工具等）、值得关注的项目。
3. 不要把结果保存为文件。
4. 若抓取失败（网络/页面结构变化），如实告知，可退而用网页搜索 "GitHub trending" 获取。
