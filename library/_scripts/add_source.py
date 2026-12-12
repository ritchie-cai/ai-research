#!/usr/bin/env python3
"""Add one paper / blog / essay to the domain library.

Examples
--------
# arXiv paper (metadata + PDF fetched automatically)
python3 library/_scripts/add_source.py https://arxiv.org/abs/2609.00006 \
    --domain 01-ai-agents --slug harness-engineering-2609.00006

# Web article (original.html + article.md extracted automatically)
python3 library/_scripts/add_source.py https://example.com/post \
    --domain 02-ai-industry --slug 2026-12-01-example-post \
    --zh "一句话中文摘要"

# Blocked origin: use a full-text mirror file instead of fetching
python3 library/_scripts/add_source.py https://blocked.example/post \
    --domain 05-tech-industry --slug 2026-12-01-blocked \
    --zh "中文摘要" --mirror-file /tmp/post.md \
    --mirror-url https://mirror.example/post.md --blocked-reason "HTTP 403"

The --zh summary is required: it is what the Chinese index shows.
"""
import argparse
import json
import re
import subprocess
import sys
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path
from xml.etree import ElementTree as ET

from lxml import html as lxml_html

sys.path.insert(0, str(Path(__file__).resolve().parent))
import html2md  # noqa: E402
from rebuild_index import LIB, MANIFEST, rebuild  # noqa: E402

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
ARXIV_RE = re.compile(r"arxiv\.org/(?:abs|pdf)/(\d{4}\.\d{4,5})(?:v\d+)?")
KIND_TYPE = {"论文": "paper", "博客": "blog", "文章": "essay", "演讲": "talk"}
KINDS = list(KIND_TYPE)
TODAY = date.today().isoformat()
CHROME = re.compile(
    r"\n\n\[\d{1,2}(?:st|nd|rd|th) [A-Za-z]+ \d{4}\]\([^)]*\) at [^\n]*Follow me on[^\n]*\s*$")


def fetch(url):
    req = urllib.request.Request(url, headers={
        "User-Agent": UA,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
    })
    with urllib.request.urlopen(req, timeout=45) as resp:
        return resp.read()


def rel(path):
    return path.relative_to(LIB).as_posix()


# ------------------------------------------------------------------ arXiv
def arxiv_record(arxiv_id):
    """Return title, authors, published date from the arXiv API."""
    try:
        raw = fetch(f"https://export.arxiv.org/api/query?id_list={arxiv_id}")
        ns = {"a": "http://www.w3.org/2005/Atom"}
        entry = ET.fromstring(raw).find("a:entry", ns)
        title = " ".join((entry.findtext("a:title", "", ns) or "").split())
        authors = [a.findtext("a:name", "", ns)
                   for a in entry.findall("a:author", ns)]
        published = (entry.findtext("a:published", "", ns) or "")[:10]
        return title, ", ".join(a for a in authors if a), published
    except Exception:  # noqa: BLE001 - offline / API change: caller falls back
        return None


def add_arxiv(args, domain_dir):
    arxiv_id = ARXIV_RE.search(args.url).group(1)
    slug = args.slug or f"arxiv-{arxiv_id}"
    out = domain_dir / slug
    out.mkdir(parents=True, exist_ok=True)

    record = arxiv_record(arxiv_id)
    title = args.title or (record[0] if record else None)
    author = args.author or (record[1] if record else "")
    published = args.date or (record[2] if record else "")
    if not title:
        sys.exit("could not determine the arXiv title; pass --title explicitly")

    pdf = out / f"{arxiv_id}.pdf"
    raw = fetch(f"https://arxiv.org/pdf/{arxiv_id}")
    if not raw.startswith(b"%PDF"):
        sys.exit(f"arXiv did not return a PDF for {arxiv_id} (got {raw[:40]!r})")
    pdf.write_bytes(raw)
    txt = out / f"{arxiv_id}.txt"
    subprocess.run(["pdftotext", "-enc", "UTF-8", str(pdf), str(txt)], check=True)

    return {
        "slug": slug, "domain": domain_dir.name, "kind": args.kind or "论文",
        "title": title, "zh": args.zh, "author": author,
        "date": published or TODAY, "source": args.url,
        "note": args.note or "", "mirror": False, "session": args.session,
        "files": [{"name": pdf.name}, {"name": txt.name}],
    }


# ------------------------------------------------------------------ HTML
def pick_container(doc):
    selectors = [
        '//article',
        '//*[@itemprop="articleBody"]',
        '//div[contains(@class,"entryPage")]',
        '//div[contains(@class,"post-body") or contains(@class,"post-content") '
        'or contains(@class,"entry-content") or contains(@class,"article-content") '
        'or contains(@class,"blog-post")]',
        '//main',
    ]
    cands = []
    for sel in selectors:
        for el in doc.xpath(sel):
            cands.append(el)
    if not cands and doc.body is not None:
        cands = [doc.body]
    if not cands:
        sys.exit("no content container found in the page")
    return max(cands, key=lambda e: len(" ".join(e.text_content().split())))


MONTHS = {m.lower(): i for i, m in enumerate(
    ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
     "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], 1)}


def parse_date(value):
    """Normalize the usual date spellings to YYYY-MM-DD."""
    if not value:
        return None
    value = " ".join(str(value).split())
    m = re.search(r"(\d{4})-(\d{2})-(\d{2})", value)
    if m:
        return f"{m.group(1)}-{m.group(2)}-{m.group(3)}"
    m = re.search(r"(\d{1,2})(?:st|nd|rd|th)?\s+([A-Za-z]{3,9})\.?\s+(\d{4})", value)
    if m and m.group(2)[:3].lower() in MONTHS:
        return f"{m.group(3)}-{MONTHS[m.group(2)[:3].lower()]:02d}-{int(m.group(1)):02d}"
    return None


def date_from_url(url):
    m = re.search(r"/(20\d{2})/([A-Za-z]{3})/(\d{1,2})/", url)
    if m and m.group(2).lower() in MONTHS:
        return f"{m.group(1)}-{MONTHS[m.group(2).lower()]:02d}-{int(m.group(3)):02d}"
    return None


def page_meta(doc, url=""):
    def one(*names):
        for name in names:
            for el in doc.xpath(f'//meta[@property="{name}" or @name="{name}"]'):
                val = (el.get("content") or "").strip()
                if val:
                    return val
        return None

    title = one("og:title", "twitter:title")
    author = one("author", "article:author", "og:article:author")
    published = one("article:published_time", "date", "og:published_time")
    if not published:
        el = doc.xpath('//time[@datetime]')
        if el:
            published = el[0].get("datetime")
    if not published:
        el = doc.xpath("//time")
        if el and (el[0].text or "").strip():
            published = el[0].text.strip()
    if not title:
        el = doc.xpath("//title")
        title = (el[0].text or "").strip() if el else None
    if title:
        title = re.sub(r"\s+", " ", title)
    published = parse_date(published)
    if not published:
        # visible date near the top of the article, e.g. "24th November 2026"
        head = " ".join(doc.text_content()[:4000].split())
        published = parse_date(head)
    if not published:
        published = date_from_url(url)
    if author:
        author = re.sub(r"\s+", " ", author).strip()
    return title, author, published


def normalize_markdown(md, title):
    md = CHROME.sub("\n", md)
    lines = md.splitlines()
    # drop the page's own title heading (any level), the front matter carries it
    def plain(x):
        return re.sub(r"[^\w\u4e00-\u9fff]+", "", x).lower()

    if lines:
        m = re.match(r"^#{1,6}\s+(.*)$", lines[0])
        if m and plain(m.group(1)) == plain(title):
            lines.pop(0)
    md = "\n".join(lines).strip()
    # flatten section headings; the item title is the only level-1 heading
    md = re.sub(r"^#{1,6}\s+", "## ", md, flags=re.M)
    return re.sub(r"\n{3,}", "\n\n", md).strip()


def front_matter(meta):
    lines = ["---"]
    for k, v in meta.items():
        lines.append(f"{k}: {json.dumps(v, ensure_ascii=False)}")
    lines.append("---")
    return "\n".join(lines) + "\n"


def write_article(path, meta, title, author, source, body):
    byline = f"*{author or '佚名'} · {meta['date']} · [原文]({source})*"
    text = front_matter(meta) + f"\n# {title}\n\n{byline}\n\n{body}\n"
    path.write_text(text, encoding="utf-8")


def add_html(args, domain_dir):
    slug = args.slug
    if not slug:
        sys.exit("--slug is required for non-arXiv sources (e.g. 2026-12-01-post-name)")
    out = domain_dir / slug
    out.mkdir(parents=True, exist_ok=True)

    if args.mirror_file:
        body = Path(args.mirror_file).read_text(encoding="utf-8")
        mirror_fm = {}
        if body.startswith("---\n"):
            parts = body.split("---\n", 2)
            if len(parts) == 3:
                for line in parts[1].splitlines():
                    m = re.match(r"^([a-z_]+):\s*(.*)$", line)
                    if m:
                        mirror_fm[m.group(1)] = m.group(2).strip().strip('"')
                body = parts[2]
        body = body.lstrip("\n")
        title = args.title or mirror_fm.get("title")
        if not title:
            m = re.search(r"^#\s+(.+)$", body, re.M)
            title = m.group(1).strip() if m else None
        if not title:
            sys.exit("mirror file has no '# Title' heading; pass --title")
        # drop the mirror's title and summary blockquote, ours are regenerated
        if body.startswith("# "):
            body = body.split("\n", 1)[1].lstrip("\n")
        if body.startswith(">"):
            body = "\n".join(body.splitlines()[1:]).lstrip("\n")
        body = normalize_markdown(body, title)
        author = args.author or mirror_fm.get("author") or ""
        published = (args.date or parse_date(mirror_fm.get("published_at"))
                     or parse_date(mirror_fm.get("date")) or TODAY)
        (out / "PROVENANCE.md").write_text(
            "# 获取说明 · Provenance\n\n"
            f"- 原文（canonical）：{args.url}\n"
            f"- 直接抓取：{args.blocked_reason or '原站不可达'}\n"
            f"- 实际文本来源：{args.mirror_url or args.mirror_file}（完整转载全文）\n"
            f"- 抓取日期：{TODAY}\n\n"
            "本目录没有 `original.html`：原站在当前网络环境下不可达，正文取自上述镜像的全文版本。\n"
            "文本未改写，仅去掉了镜像自身的 YAML 头与重复标题。引用请以 canonical URL 为准。\n",
            encoding="utf-8")
        mirror = True
    else:
        try:
            raw = fetch(args.url)
        except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError) as exc:
            sys.exit(f"fetch failed ({exc}); retry with --mirror-file/--mirror-url "
                     "and --blocked-reason")
        (out / "original.html").write_bytes(raw)
        doc = lxml_html.fromstring(raw)
        page_title, page_author, page_date = page_meta(doc, args.url)
        title = args.title or page_title
        author = args.author or page_author or ""
        published = args.date or page_date or TODAY
        if not title:
            sys.exit("could not determine the page title; pass --title")
        container = pick_container(doc)
        body = html2md.blocks(container, args.url)
        body = normalize_markdown(body, title)
        mirror = False

    # the page often repeats its own publication date right under the title
    first, _, rest = body.partition("\n")
    if first.strip() and len(first.strip()) < 40 and parse_date(first.strip()) == published:
        body = rest.lstrip("\n")
        first, _, rest = body.partition("\n")
        if first.strip() and len(first.strip()) < 40 and parse_date(first.strip()) == published:
            body = rest.lstrip("\n")

    if len(body.split()) < 150:
        sys.exit(f"extracted body is only {len(body.split())} words; "
                 "the page probably needs a different container or a mirror")
    cjk = len(re.findall(r"[\u4e00-\u9fff]", body[:3000]))
    meta = {
        "title": title, "author": author, "date": published,
        "type": KIND_TYPE[args.kind or "博客"], "source": args.url,
        "domain": domain_dir.name, "language": "zh" if cjk > 100 else "en",
        "retrieved": TODAY,
    }
    write_article(out / "article.md", meta, title, author, args.url, body)

    files = ([{"name": "article.md"}] if mirror
             else [{"name": "article.md"}, {"name": "original.html"}])
    return {
        "slug": slug, "domain": domain_dir.name, "kind": args.kind or "博客",
        "title": title, "zh": args.zh, "author": author,
        "date": published, "source": args.url, "note": args.note or "",
        "mirror": mirror, "session": args.session, "files": files,
    }


# ------------------------------------------------------------------ main
def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("url")
    p.add_argument("--domain", required=True, help="e.g. 01-ai-agents")
    p.add_argument("--slug", help="directory name; default: arXiv id")
    p.add_argument("--zh", required=True, help="one-line Chinese summary for the index")
    p.add_argument("--kind", choices=KINDS, help="default: 论文 for arXiv, 博客 otherwise")
    p.add_argument("--title"), p.add_argument("--author"), p.add_argument("--date")
    p.add_argument("--note", default="", help="extra note shown in the index")
    p.add_argument("--session", help="source DSH session id prefix (8 chars)")
    p.add_argument("--mirror-file", help="local markdown with the full text")
    p.add_argument("--mirror-url", help="URL the mirror file came from")
    p.add_argument("--blocked-reason", help="why the origin could not be fetched")
    args = p.parse_args()

    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    domain_dir = LIB / args.domain
    if not domain_dir.is_dir():
        sys.exit(f"unknown domain {args.domain!r}; available: "
                 + ", ".join(d["dir"] for d in manifest["domains"]))
    m = ARXIV_RE.search(args.url)
    if m and not args.slug:
        args.slug = f"arxiv-{m.group(1)}"
    if any(i["domain"] == args.domain and i["slug"] == args.slug for i in manifest["items"]):
        sys.exit(f"{args.domain}/{args.slug} already exists")

    if ARXIV_RE.search(args.url):
        item = add_arxiv(args, domain_dir)
    else:
        if not args.kind:
            args.kind = "博客"
        item = add_html(args, domain_dir)

    item.setdefault("note", "")
    manifest["items"].append(item)
    MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
                        encoding="utf-8")
    problems = rebuild()
    print(f'added {item["domain"]}/{item["slug"]}  ({item["kind"]}, {item["title"][:70]})')
    for f in item["files"]:
        print("   ", rel(LIB / item["domain"] / item["slug"] / f["name"]))
    for prob in problems:
        print("warning:", prob, file=sys.stderr)


if __name__ == "__main__":
    main()
