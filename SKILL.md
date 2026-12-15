---
name: github-trending
description: 查看 GitHub Trending 热门仓库的日榜、周榜、月榜，可按编程语言筛选。用户提到"GitHub 热门/趋势/trending/日榜/周榜/月榜/最近火的开源项目"时使用。结果直接在对话中输出，不写本地文件。
---

# GitHub Trending

运行脚本（仅依赖 Python 3 标准库），输出 Markdown 表格到 stdout：

```bash
python3 <skill_dir>/scripts/trending.py [daily|weekly|monthly] [language] [--limit N]
```

- `daily`（默认）= 日榜，`weekly` = 周榜，`monthly` = 月榜
- `language` 可选，如 `python`、`typescript`、`rust`、`go`（使用 GitHub URL 中的小写写法）
- `--limit` 默认 25

示例：`python3 scripts/trending.py weekly python --limit 10`

## 输出要求

1. 把表格结果直接展示给用户（可翻译描述为中文）。
2. 末尾用 2-4 句话总结趋势：热门方向（如 AI Agent、LLM 工具等）、值得关注的项目。
3. 不要把结果保存为文件。
4. 若抓取失败（网络/页面结构变化），如实告知，可退而用网页搜索 "GitHub trending" 获取。
