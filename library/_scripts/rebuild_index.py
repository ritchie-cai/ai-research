#!/usr/bin/env python3
"""Refresh library/MANIFEST.json facts and regenerate library/README.md.

Usage: python3 library/_scripts/rebuild_index.py [--check]

The manifest is the source of truth for metadata; this script recomputes the
derived fields (bytes, sha256, pages, word counts, domain counts) from the
files on disk and renders the Chinese index.
"""
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter
from datetime import date
from pathlib import Path

LIB = Path(__file__).resolve().parents[1]
MANIFEST = LIB / "MANIFEST.json"
PDF_EXT = ".pdf"
KIND_ORDER = ["论文", "博客", "文章", "演讲"]


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def pdf_pages(path):
    try:
        out = subprocess.run(["pdfinfo", str(path)], capture_output=True, text=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        return None
    m = re.search(r"^Pages:\s+(\d+)", out, re.M)
    return int(m.group(1)) if m else None


def markdown_words(path):
    text = path.read_text(encoding="utf-8")
    if text.startswith("---\n"):
        parts = text.split("---\n", 2)
        if len(parts) == 3:
            text = parts[2]
    return len(re.findall(r"\S+", text))


def refresh(manifest):
    """Recompute derived fields; return list of problems found."""
    problems = []
    counts = Counter()
    for item in manifest["items"]:
        rel = f'{item["domain"]}/{item["slug"]}'
        item["path"] = rel
        d = LIB / rel
        if not d.is_dir():
            problems.append(f"missing directory: {rel}")
            continue
        counts[item["domain"]] += 1
        for f in item.get("files", []):
            p = d / f["name"]
            if not p.exists():
                problems.append(f"missing file: {rel}/{f['name']}")
                continue
            f["bytes"] = p.stat().st_size
            f["sha256"] = sha256(p)
            if f["name"].endswith(PDF_EXT):
                pages = pdf_pages(p)
                if pages:
                    f["pages"] = pages
        words = None
        article = d / "article.md"
        if article.exists():
            words = markdown_words(article)
        item["words"] = words
        listed = {f["name"] for f in item.get("files", [])}
        extra = sorted(p.name for p in d.iterdir()
                       if p.is_file() and p.name not in listed and p.name != "PROVENANCE.md")
        if extra:
            problems.append(f"{rel}: unlisted files {extra}")
    for dom in manifest["domains"]:
        dom["items"] = counts[dom["dir"]]
    manifest["generated"] = date.today().isoformat()
    return problems


def size_label(n):
    return f"{n / 1024 / 1024:.1f} MB" if n >= 1e6 else f"{n / 1024:.0f} KB"


def fmt_int(n):
    return f"{n:,}"


def render(manifest):
    out = []
    w = out.append
    items = manifest["items"]
    domains = manifest["domains"]
    kinds = Counter(i["kind"] for i in items)
    kind_text = "、".join(f"{k} {kinds[k]}" for k in KIND_ORDER if kinds[k])

    w("# 研究会话文献库")
    w("")
    w(f"> 从本工作空间（`ai-research`）的历史会话中提取的 **{len(items)} 篇论文与文章**，"
      f"按 **{len(domains)} 个领域**归档：")
    w("> 每篇保留原文（PDF / 原始 HTML）与可检索的纯文本，并记录来源、日期与获取方式。")
    w(f"> 整理日期：{manifest['generated']}")
    w("")
    w("## 一览")
    w("")
    w("| 领域 | 篇数 | 内容 |")
    w("| --- | ---: | --- |")
    for d in domains:
        w(f'| [{d["label"]}]({d["dir"]}/) `{d["dir"]}/` | {d["items"]} | {d["description"]} |')
    w(f"| **合计** | **{len(items)}** | {kind_text} |")
    w("")
    w("## 目录结构")
    w("")
    w("```")
    w("library/")
    for d in domains:
        w(f'├── {d["dir"]}/')
        ditems = [x for x in items if x["domain"] == d["dir"]]
        for j, it in enumerate(ditems):
            stem = "│   "
            w(f'{stem}{"└──" if j == len(ditems) - 1 else "├──"} {it["slug"]}/')
            for k, f in enumerate(it["files"]):
                w(f'{stem}{"    " if j == len(ditems) - 1 else "│   "}'
                  f'{"└──" if k == len(it["files"]) - 1 else "├──"} {f["name"]}')
    w("├── README.md")
    w("├── MANIFEST.json")
    w("└── _scripts/                 # 维护脚本（见 AGENTS.md）")
    w("```")
    w("")

    for d in domains:
        w(f'## {d["dir"].split("-")[0]} · {d["label"]}')
        w("")
        w(d["description"])
        w("")
        for it in [x for x in items if x["domain"] == d["dir"]]:
            w(f'### {it["title"]}')
            w("")
            w(it["zh"])
            w("")
            w(f'- **类型**：{it["kind"]}　**作者**：{it["author"]}　**日期**：{it["date"]}')
            head = next((f for f in it["files"] if "pages" in f), None)
            if head:
                w(f'- **篇幅**：{head["pages"]} 页')
            elif it.get("words"):
                w(f'- **篇幅**：约 {fmt_int(it["words"])} 词')
            w(f'- **原文**：<{it["source"]}>')
            w(f'- **本地**：{it["path"]}/')
            for f in it["files"]:
                w(f'  - [{f["name"]}]({it["path"]}/{f["name"]}) — {size_label(f["bytes"])}')
            if it.get("note"):
                note = it["note"]
                if it.get("mirror"):
                    note += f' 获取说明见 [PROVENANCE.md]({it["path"]}/PROVENANCE.md)。'
                w(f'- **备注**：{note}')
            w("")

    w("## 会话溯源")
    w("")
    w("| 文献 | 来源会话 |")
    w("| --- | --- |")
    for it in items:
        title = it["title"]
        w(f'| {title[:60]}{"…" if len(title) > 60 else ""} | `{it.get("session") or "—"}` |')
    w("")
    w("会话记录位于 `~/.dsh/sessions/--Users-ritchie-dev-ai-claude-code-ai-research--/`，")
    w("解压 `session.v4.jsonl.zstd` 后提取用户消息中的链接即可得到候选清单。")
    w("")
    w("## 获取方式与校验")
    w("")
    w("- **PDF**：直接下载原始文件（arXiv / IAS），`pdftotext` 生成同名 `.txt` 便于全文检索。")
    w("- **HTML**：保存 `original.html` 原始页面，并抽取 `article.md`（YAML front matter + 正文 Markdown）。")
    w("- **镜像**：原站不可达时，正文取自带 `canonical_url` 的完整转载，未改写内容，")
    w("  并在条目目录下附 `PROVENANCE.md` 说明抓取失败原因。")
    w("")
    w("PDF 完整性（sha256）：")
    w("")
    w("| 文件 | sha256 |")
    w("| --- | --- |")
    for it in items:
        for f in it["files"]:
            if f["name"].endswith(PDF_EXT) and f.get("sha256"):
                w(f'| `{it["path"]}/{f["name"]}` | `{f["sha256"]}` |')
    w("")
    w("博客正文的标题、作者、日期、原文链接写在 `article.md` 的 front matter 中，可直接被静态站点或脚本读取；")
    w("全部元数据的机器可读版本见 [MANIFEST.json](MANIFEST.json)。新增文献的流程见仓库根目录 `AGENTS.md`。")
    w("")
    return "\n".join(out)


def rebuild():
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    problems = refresh(manifest)
    MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (LIB / "README.md").write_text(render(manifest), encoding="utf-8")
    return problems


def main():
    problems = rebuild()
    if "--check" in sys.argv and problems:
        print("\n".join(problems), file=sys.stderr)
        sys.exit(1)
    print(f"README + MANIFEST rebuilt: {len(json.loads(MANIFEST.read_text())['items'])} items")
    for p in problems:
        print("warning:", p, file=sys.stderr)


if __name__ == "__main__":
    main()
