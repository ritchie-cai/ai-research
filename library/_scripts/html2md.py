"""Minimal, dependency-light HTML -> Markdown converter for article containers."""
import re
import sys
from urllib.parse import urljoin

from lxml import html

BLOCK = {
    "h1", "h2", "h3", "h4", "h5", "h6", "p", "blockquote", "ul", "ol", "pre",
    "hr", "table", "figure", "div", "section", "article", "main", "aside",
    "header", "footer", "form", "iframe", "lite-youtube", "noscript", "dt", "dd",
}
SKIP = {
    "script", "style", "noscript", "svg", "button", "form", "iframe",
    "lite-youtube", "nav",
}


def clean(s):
    return re.sub(r"[ \t\r\f\v]+", " ", s)


def inline_node(ch, base):
    """Render one inline element (without its tail) as markdown."""
    tag = ch.tag.lower()
    if tag in SKIP:
        return ""
    if tag in ("strong", "b"):
        return "**" + inner(ch, base).strip() + "**"
    if tag in ("em", "i"):
        return "*" + inner(ch, base).strip() + "*"
    if tag == "code":
        return "`" + (ch.text_content() or "").strip() + "`"
    if tag == "a":
        href = ch.get("href") or ""
        txt = inner(ch, base).strip()
        if href and not href.startswith(("#", "javascript:")):
            return f"[{txt}]({urljoin(base, href)})"
        return txt
    if tag == "img":
        src = ch.get("src") or ch.get("data-src") or ""
        alt = (ch.get("alt") or "").strip()
        return f"![{alt}]({urljoin(base, src)})" if src else ""
    if tag == "br":
        return "  \n"
    return inner(ch, base)


def inner(node, base):
    """Render the children of node plus its text, honoring tails."""
    out = []
    if node.text:
        out.append(clean(node.text))
    for ch in node:
        if not isinstance(ch.tag, str):
            if ch.tail:
                out.append(clean(ch.tail))
            continue
        out.append(inline_node(ch, base))
        if ch.tail:
            out.append(clean(ch.tail))
    return "".join(out)


def blocks(node, base, depth=0):
    parts, buf = [], []

    def flush():
        text = "".join(buf).strip()
        if text:
            parts.append(re.sub(r"[ \t]*\n[ \t]*", "\n", text).strip())
        buf.clear()

    for ch in node:
        if not isinstance(ch.tag, str):
            if ch.tail:
                buf.append(clean(ch.tail))
            continue
        tag = ch.tag.lower()
        if tag in SKIP:
            if ch.tail:
                buf.append(clean(ch.tail))
            continue
        if tag not in BLOCK:
            buf.append(inline_node(ch, base))
            if ch.tail:
                buf.append(clean(ch.tail))
            continue

        flush()
        tail = clean(ch.tail) if ch.tail else ""

        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            txt = inner(ch, base).strip()
            if txt:
                parts.append(f"{'#' * min(int(tag[1]), 6)} {txt}")
        elif tag == "p":
            txt = inner(ch, base).strip()
            if txt:
                parts.append(txt)
        elif tag == "blockquote":
            body = blocks(ch, base, depth + 1) or inner(ch, base).strip()
            quoted = "\n".join(">" + (" " + ln if ln else "") for ln in body.splitlines())
            parts.append(quoted)
        elif tag in ("ul", "ol"):
            ordered = tag == "ol"
            lines = []
            for i, li in enumerate(ch.iterchildren("li"), 1):
                marker = f"{i}." if ordered else "-"
                if any(isinstance(c.tag, str) and c.tag.lower() in BLOCK for c in li):
                    body = blocks(li, base, depth + 1)
                else:
                    body = inner(li, base)
                    body = re.sub(r"[ \t]*\n[ \t]*", " ", body)
                body = body.strip()
                if not body:
                    continue
                first, *rest = body.splitlines()
                lines.append(f"{marker} {first}")
                lines.extend(("   " + r) if r.strip() else "" for r in rest)
            if lines:
                parts.append("\n".join(lines))
        elif tag == "pre":
            code = ch.text_content() or ""
            m = re.search(r"language-([\w+-]+)", ch.get("class") or "")
            parts.append(f"```{m.group(1) if m else ''}\n{code.strip(chr(10))}\n```")
        elif tag == "hr":
            parts.append("---")
        elif tag == "table":
            rows = []
            for tr in ch.iter("tr"):
                cells = [inner(c, base).strip().replace("\n", " ") for c in tr
                         if isinstance(c.tag, str) and c.tag.lower() in ("td", "th")]
                if cells:
                    rows.append("| " + " | ".join(cells) + " |")
            if rows:
                sep = "| " + " | ".join(["---"] * len(cells)) + " |"
                parts.append("\n".join([rows[0], sep] + rows[1:]))
        else:  # generic container: recurse
            body = blocks(ch, base, depth + 1)
            if body.strip():
                parts.append(body)
        if tail:
            buf.append(tail)

    flush()
    return "\n\n".join(p for p in parts if p.strip())


def convert(html_path, selector, base_url, out_path):
    doc = html.parse(html_path)
    nodes = doc.xpath(selector)
    if not nodes:
        raise SystemExit(f"selector not found: {selector}")
    md = re.sub(r"\n{3,}", "\n\n", blocks(nodes[0], base_url)).strip() + "\n"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(md)
    return md


if __name__ == "__main__":
    html_path, selector, base_url, out_path = sys.argv[1:5]
    md = convert(html_path, selector, base_url, out_path)
    print(f"{out_path}: {len(md)} chars, {len(md.split())} words")
