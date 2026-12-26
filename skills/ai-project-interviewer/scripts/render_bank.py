"""Render a local, non-executable question bank. Python 3.9+."""
import argparse
import json
from html import escape
from pathlib import Path


def field(obj, name, location):
    value = obj.get(name) if isinstance(obj, dict) else None
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{location}.{name} 必须是非空文本")
    return escape(value.strip())


def render(data):
    title = field(data, "title", "bank")
    rows = data.get("questions")
    if not isinstance(rows, list) or not rows:
        raise ValueError("questions 必须是非空列表")
    cards, links, seen = [], [], set()
    count = 0
    for n, row in enumerate(rows, 1):
        loc = f"Q{n:02}"
        topic, source, question, brief, analysis, spoken = (
            field(row, key, loc)
            for key in ("topic", "source", "question", "brief", "analysis", "spoken")
        )
        if question in seen:
            raise ValueError(f"{loc} 主问题重复")
        seen.add(question)
        follow = row.get("followups")
        if not isinstance(follow, list) or not follow:
            raise ValueError(f"{loc}.followups 缺少追问")
        links.append(f'<a href="#q{n}">{loc}　{topic}</a>')
        parts = [f'<article id="q{n}"><small>{loc}　/　{topic}</small><h2>{question}</h2>',
                 f'<div class="source">{source}</div>',
                 f'<details><summary>查看思路、解析和口述示范</summary><p>{brief}</p>',
                 f'<h3>详细解析</h3><p>{analysis}</p><h3>口述示范</h3><blockquote>{spoken}</blockquote></details>']
        for j, sub in enumerate(follow, 1):
            where = f"{loc}.followups[{j-1}]"
            q = field(sub, "question", where)
            a = field(sub, "answer", where)
            parts.append(f'<details><summary>追问 {j}　{q}</summary><p>{a}</p></details>')
            count += 1
        cards.append("".join(parts) + '<a href="#top">回到目录 ↑</a></article>')
    return (f'<!doctype html><html lang="zh-CN"><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{title}</title><style>{CSS}</style><body id="top">'
            f'<header><small>AI 项目面试官　/　离线自测</small><h1>{title}</h1>'
            f'<div>{len(rows)} 道主问题 · {count} 道追问　先口述，再点开参考答案。</div></header>'
            f'<nav>{"".join(links)}</nav><main>{"".join(cards)}</main></body></html>'), len(rows), count


CSS = """
*{box-sizing:border-box}body{max-width:920px;margin:auto;padding:3vw 16px;background:#f1f6f5;
font:16px/1.8 system-ui,"Microsoft YaHei",sans-serif;color:#163540;overflow-wrap:anywhere}
header,article{padding:clamp(17px,4vw,34px);border-radius:16px;margin-bottom:18px}
header{background:#133e47;color:white}header small{color:#a8ebcf}
h1,h2,h3{line-height:1.45;margin:8px 0 12px}h1{font-size:clamp(24px,5vw,36px)}h2{font-size:21px}
nav{display:flex;flex-wrap:wrap;gap:8px;margin:16px 0}nav a{background:#dceee8;border-radius:8px;padding:6px 12px}
a,small,h3{font-size:14px;color:#006859;font-weight:650;text-decoration:none}a:hover{text-decoration:underline}
article{background:white;border:1px solid #dce9e5;scroll-margin-top:14px}article:target{border-color:#2d9982}
.source{color:#59707b;font-size:14px;margin-bottom:16px}summary{cursor:pointer;padding:10px 0;font-weight:620}
details{border-top:1px solid #deebe8}p,blockquote{white-space:pre-wrap;margin:4px 0 15px}
blockquote{background:#ecf8f3;border-left:3px solid #199577;padding:14px}
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        if args.output.suffix.lower() != ".html":
            raise ValueError("输出路径应以 .html 结尾")
        page, total, extra = render(json.loads(args.input.read_text(encoding="utf-8-sig")))
        with args.output.open("x", encoding="utf-8") as output:
            output.write(page)
        print(f"{total} 道主问题，{extra} 道追问")
    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
