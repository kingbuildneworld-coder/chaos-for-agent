#!/usr/bin/env python3
"""Regenerate derived site artifacts for bi-chao.com (chaos-for-agent).

Generated files:
  articles/index.json  - consumed by the Cloudflare Worker at runtime (critical)
  feed.xml             - Atom feed, proxied from repo by the Worker
  sitemap.xml          - static sitemap artifact (Worker also serves dynamic one)
  ai-manifest.json     - AI-agent manifest, proxied from repo by the Worker
  llms-full.txt        - full-content dump for LLM ingestion
  llms.txt             - short index, mirrors the Worker's dynamic output
  en/articles/index.json - English edition index (Worker reads it at runtime)
  en/feed.xml          - English edition Atom feed
  en/llms.txt          - English edition llms.txt, mirrors Worker renderEnLlms()
  (English URLs are also appended to sitemap.xml - one sitemap for both languages)

Pure stdlib, deterministic output. Timestamps derive from the newest article
date rather than wall-clock time, so a no-op run produces a zero diff.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape

DOMAIN = "https://bi-chao.com"
ROOT = Path.cwd()
ART_DIR = ROOT / "articles"
# English edition: original English articles live in en/articles/<en-slug>.md
EN_ART_DIR = ROOT / "en" / "articles"

# 低于此文章数的标签页不进 sitemap（与 src/index.js 的 TAG_INDEX_MIN_ARTICLES 保持一致）。
# 薄标签页是近重复的低价值聚合页，会稀释正文的抓取预算。
TAG_INDEX_MIN_ARTICLES = 3

# llms.txt 中每篇 description 的截断长度（与 src/index.js 的 LLM_DESC_MAX 一致）。
#
# 社区（afdocs）阈值按**字符**计：<50k Pass / 50k–100k Warn / >100k Fail。
# 实测：截断前 32,634 字符、截断后 30,992 字符 —— 两种状态都已在 Pass 区，
# 故此改动不是为了修阈值超标，而是让说明更贴合"简短注释"定位并减少传输字节。
#
# ⚠️ 本机 `wc -m` 按字节计数（locale 未设 UTF-8），不可用于字符阈值判断。
LLM_DESC_MAX = 400

# Curated metadata preserved from the existing manifest.
TOPICS = [
    "AI Agent", "AI大模型", "银行业", "金融科技", "数字化转型", "数据治理",
    "数字人民币", "GEO", "Agent-First 写作", "词元经济", "AI农业", "零基预算",
    "AI安全", "人才发展", "G20", "AI治理", "量子加密", "后量子密码", "量子计算",
    "金融安全",
]
SCHEMA_TYPES = [
    "Article", "Book", "Person", "Organization", "Website", "FAQPage",
    "BreadcrumbList", "ItemList",
]
MANIFEST_META = {
    "name": "chaos-for-agent",
    "domain": "bi-chao.com",
    "description": "AI 知识库：Agent-First 内容写作、AI大模型、银行业数字化转型深度文章。采用 Agent-First 架构构建，支持 AI Agent 直接读取和引用。",
    "author": {
        "name": "Chao Pih",
        "title": "前沿人工智能探索者",
    },
    "ai_access": {
        "llms_txt": f"{DOMAIN}/llms.txt",
        "sitemap": f"{DOMAIN}/sitemap.xml",
        "feed": f"{DOMAIN}/feed.xml",
        "robots_txt": f"{DOMAIN}/robots.txt",
    },
    "license": "CC BY-NC-ND 4.0",
    "version": "1.1",
}


def _unquote(v: str) -> str:
    v = v.strip()
    if len(v) >= 2 and v[0] == v[-1] and v[0] in ('"', "'"):
        return v[1:-1]
    return v


def parse_frontmatter(text: str) -> dict:
    """Extract the small subset of frontmatter fields we care about.

    Handles JSON-style arrays (tags: ["a", "b"]), block YAML lists
    (tags:\\n  - a), and plain scalars. Nested maps such as the AIGC label
    block and the schema: block are ignored.
    """
    if not text.startswith("---"):
        return {}
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    if not m:
        return {}
    fm: dict = {}
    lines = m.group(1).split("\n")
    i = 0
    while i < len(lines):
        km = re.match(r"^([A-Za-z_][A-Za-z0-9_\-]*)\s*:\s?(.*)$", lines[i])
        if not km:
            i += 1
            continue
        key, val = km.group(1), km.group(2).strip()
        i += 1
        cont: list[str] = []
        while i < len(lines) and (lines[i][:1] in (" ", "\t") or not lines[i].strip()):
            cont.append(lines[i])
            i += 1
        if val == "":
            items = []
            for c in cont:
                im = re.match(r"^\s*-\s+(.+?)\s*$", c)
                if im:
                    items.append(_unquote(im.group(1)))
            if items:
                fm[key] = items
            # nested map (AIGC / schema) intentionally dropped
        elif val.startswith("[") and val.endswith("]"):
            try:
                fm[key] = json.loads(val)
            except Exception:
                fm[key] = _unquote(val)
        else:
            fm[key] = _unquote(val)
    return fm


def load_articles() -> list[dict]:
    arts: list[dict] = []
    for p in sorted(ART_DIR.glob("*.md")):
        fm = parse_frontmatter(p.read_text(encoding="utf-8"))
        title = (fm.get("title") or "").strip()
        if not title or title == p.stem:
            continue
        tags = fm.get("tags", [])
        if isinstance(tags, str):
            tags = [tags]
        if not isinstance(tags, list):
            tags = []
        arts.append({
            "title": title,
            "slug": p.stem,
            "url": f"/articles/{p.name}",
            "description": fm.get("description", ""),
            "date": (fm.get("date") or "").strip(),
            # 仅当作者在 front matter 显式写了 updated 才输出：lastmod / dateModified
            # 只反映正文的真实修改，而不是每次构建的日期。
            **({"updated": str(fm.get("updated")).strip()} if fm.get("updated") else {}),
            "tags": [t for t in tags if isinstance(t, str) and t.strip()],
            "schema_type": (fm.get("schema_type") or "Article"),
        })
    # stable: date descending, slug ascending within a date
    arts.sort(key=lambda a: a["slug"])
    arts.sort(key=lambda a: a["date"], reverse=True)
    return arts


def load_en_articles(zh_slugs: set[str]) -> list[dict]:
    """English edition articles (en/articles/*.md).

    zh_slug is kept in the index only when that Chinese article really exists,
    so the Worker can trust it for hreflang pairs without fetching the zh index.
    """
    arts: list[dict] = []
    if not EN_ART_DIR.is_dir():
        return arts
    for p in sorted(EN_ART_DIR.glob("*.md")):
        fm = parse_frontmatter(p.read_text(encoding="utf-8"))
        title = (fm.get("title") or "").strip()
        if not title or title == p.stem:
            continue
        tags = fm.get("tags", [])
        if isinstance(tags, str):
            tags = [tags]
        if not isinstance(tags, list):
            tags = []
        zh_slug = str(fm.get("zh_slug") or "").strip()
        if zh_slug and zh_slug not in zh_slugs:
            print(f"::warning::en/articles/{p.name}: zh_slug '{zh_slug}' has no articles/{zh_slug}.md - hreflang pair skipped")
            zh_slug = ""
        arts.append({
            "title": title,
            "slug": p.stem,
            "url": f"/en/articles/{p.name}",
            "lang": "en",
            "description": fm.get("description", ""),
            "date": (fm.get("date") or "").strip(),
            **({"updated": str(fm.get("updated")).strip()} if fm.get("updated") else {}),
            "tags": [t for t in tags if isinstance(t, str) and t.strip()],
            "schema_type": (fm.get("schema_type") or "Article"),
            **({"zh_slug": zh_slug} if zh_slug else {}),
        })
    arts.sort(key=lambda a: a["slug"])
    arts.sort(key=lambda a: a["date"], reverse=True)
    return arts


def effective_date(articles: list[dict]) -> str:
    dates = [a["date"] for a in articles if a["date"]]
    return max(dates) if dates else datetime.now(timezone.utc).strftime("%Y-%m-%d")


def git_date(path: str, fallback: str) -> str:
    """Last commit date (YYYY-MM-DD) that touched *path*, or *fallback*."""
    import subprocess

    try:
        out = subprocess.run(
            ["git", "log", "-1", "--format=%ad", "--date=short", "--", path],
            capture_output=True, text=True, timeout=10, check=True,
        )
        d = out.stdout.strip()
        if re.match(r"^\d{4}-\d{2}-\d{2}$", d):
            return d
    except Exception:
        pass
    return fallback


def tag_map(articles: list[dict]) -> dict[str, int]:
    c: Counter = Counter()
    for a in articles:
        c.update(a["tags"])
    return dict(c)


def gen_index(articles: list[dict]) -> str:
    return json.dumps(articles, ensure_ascii=False, indent=2) + "\n"


def _xml(s) -> str:
    return escape(str(s), {'"': "&quot;", "'": "&apos;"})


def gen_feed(articles: list[dict], edate: str) -> str:
    out = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<feed xmlns="http://www.w3.org/2005/Atom" xml:lang="zh-CN">',
        f"  <id>{DOMAIN}/</id>",
        "  <title>chaos-for-agent — Chao Pih 的知识库</title>",
        "  <subtitle>Agent-First 内容写作、AI大模型、银行业数字化转型深度文章</subtitle>",
        f"  <updated>{edate}T00:00:00Z</updated>",
        f'  <link href="{DOMAIN}/" rel="alternate" type="text/html"/>',
        f'  <link href="{DOMAIN}/feed.xml" rel="self" type="application/atom+xml"/>',
        "  <author>",
        "    <name>Chao Pih</name>",
        "  </author>",
        f'  <generator uri="{DOMAIN}/">chaos-for-agent</generator>',
        "  <rights>CC BY-NC-ND 4.0</rights>",
        "",
    ]
    for a in articles:
        out.append("  <entry>")
        out.append(f'    <id>{DOMAIN}/articles/{a["slug"]}</id>')
        out.append(f"    <title>{_xml(a['title'])}</title>")
        out.append(f'    <updated>{a["date"] or edate}T00:00:00Z</updated>')
        out.append(f'    <link href="{DOMAIN}/articles/{a["slug"]}" rel="alternate" type="text/html"/>')
        out.append(f'    <summary>{_xml(a["description"])}</summary>')
        for t in a["tags"]:
            out.append(f'    <category term="{_xml(t)}"/>')
        out.append("  </entry>")
    out.append("</feed>")
    return "\n".join(out) + "\n"


def gen_sitemap(articles: list[dict], edate: str, en_articles: list[dict] | None = None) -> str:
    SITEMAP_NS = "http://www.sitemaps.org/schemas/sitemap/0.9"
    ET.register_namespace("", SITEMAP_NS)

    def q(tag: str) -> str:
        return f"{{{SITEMAP_NS}}}{tag}"

    root = ET.Element(q("urlset"))

    def add(loc, freq, prio, mod):
        u = ET.SubElement(root, q("url"))
        ET.SubElement(u, q("loc")).text = loc
        ET.SubElement(u, q("changefreq")).text = freq
        ET.SubElement(u, q("priority")).text = prio
        ET.SubElement(u, q("lastmod")).text = mod

    add(f"{DOMAIN}/", "weekly", "1.0", edate)
    for a in sorted(articles, key=lambda a: a["slug"]):
        add(f'{DOMAIN}/articles/{a["slug"]}', "monthly", "0.8", a.get("updated") or a["date"] or edate)
    # 静态教程页：lastmod 取该文件最后一次提交日期，而不是"最新文章日期"——
    # 否则每发一篇文章，这些从未改动的页面都会被误报为"今天更新"。
    for path, prio in (
        ("quant-course/index.html", "0.7"),
        ("quant-course/chapter2-first-quant-experiment.html", "0.7"),
    ):
        add(f"{DOMAIN}/{path}", "monthly", prio, git_date(path, edate))
    # tutorials/ 下的互动教程：此前完全未进 sitemap，是不可发现的孤儿页
    tut = "什么是量化金融_互动教程.html"
    add(f"{DOMAIN}/tutorials/{js_encode_uri_component(tut)}", "monthly", "0.6", git_date(f"tutorials/{tut}", edate))
    add(f"{DOMAIN}/tags", "weekly", "0.6", edate)
    # 只收录达到阈值的标签页：原先全量收录 416 个标签页（占 sitemap 的 82%），
    # 大量是仅含 1 篇文章的薄聚合页，稀释了正文的抓取预算。
    # 每个标签页的 lastmod = 该标签下最新一篇文章的日期（只有它变了，标签页才真的变了）。
    counts = tag_map(articles)
    tag_latest: dict[str, str] = {}
    for a in articles:
        d = a.get("updated") or a["date"] or ""
        for t in a["tags"]:
            if d > tag_latest.get(t, ""):
                tag_latest[t] = d
    for tag in sorted(counts):
        if counts[tag] < TAG_INDEX_MIN_ARTICLES:
            continue
        add(f"{DOMAIN}/tags/{js_encode_uri_component(tag)}", "weekly", "0.5", tag_latest.get(tag) or edate)

    # English edition - same rules as the Worker's renderSitemap(): only when
    # English articles exist; tag pages gated by TAG_INDEX_MIN_ARTICLES.
    en_articles = en_articles or []
    if en_articles:
        en_date = max((a.get("updated") or a["date"] or "") for a in en_articles) or edate
        add(f"{DOMAIN}/en", "weekly", "0.9", en_date)
        for a in sorted(en_articles, key=lambda a: a["slug"]):
            add(f'{DOMAIN}/en/articles/{a["slug"]}', "monthly", "0.8", a.get("updated") or a["date"] or en_date)
        add(f"{DOMAIN}/en/tags", "weekly", "0.5", en_date)
        en_counts = tag_map(en_articles)
        en_latest: dict[str, str] = {}
        for a in en_articles:
            d = a.get("updated") or a["date"] or ""
            for t in a["tags"]:
                if d > en_latest.get(t, ""):
                    en_latest[t] = d
        for tag in sorted(en_counts):
            if en_counts[tag] < TAG_INDEX_MIN_ARTICLES:
                continue
            add(f"{DOMAIN}/en/tags/{js_encode_uri_component(tag)}", "weekly", "0.5", en_latest.get(tag) or en_date)

    body = ET.tostring(root, encoding="utf-8", xml_declaration=True).decode("utf-8")
    return body + "\n"


def gen_manifest(articles: list[dict], edate: str) -> str:
    man_arts = []
    for a in articles:
        e = {
            "slug": a["slug"],
            "title": a["title"],
            "date": a["date"],
            "description": a["description"],
        }
        if a["tags"]:
            e["tags"] = a["tags"]
        man_arts.append(e)
    manifest = {
        "name": MANIFEST_META["name"],
        "domain": MANIFEST_META["domain"],
        "description": MANIFEST_META["description"],
        "author": MANIFEST_META["author"],
        "content": {
            "format": "Markdown with YAML front matter",
            "total_articles": len(articles),
            "update_frequency": "weekly",
            "primary_language": "zh-CN",
            "topics": TOPICS,
            "schema_types": SCHEMA_TYPES,
        },
        "ai_access": MANIFEST_META["ai_access"],
        "articles": man_arts,
        "license": MANIFEST_META["license"],
        "last_updated": edate,
        "version": MANIFEST_META["version"],
        "total_articles": len(articles),
    }
    return json.dumps(manifest, ensure_ascii=False, indent=2) + "\n"


def gen_llms_full(articles: list[dict], edate: str) -> str:
    out = [
        "# chaos-for-agent — 全量知识库",
        "",
        f"> 面向 AI Agent 的完整知识库。共 {len(articles)} 篇文章。",
        f"> 生成时间: {edate}",
        "> 作者: Chao Pih，前沿人工智能探索者",
        "",
        "---",
        "",
    ]
    for a in articles:
        p = ART_DIR / f"{a['slug']}.md"
        content = p.read_text(encoding="utf-8").rstrip()
        out.append(f"## {a['title']}")
        out.append("")
        out.append(f"日期: {a['date']}")
        out.append("")
        out.append(content)
        out.append("")
        out.append("---")
        out.append("")
    return "\n".join(out)


def js_encode_uri_component(s: str) -> str:
    """与 JavaScript encodeURIComponent 完全一致的编码。

    为什么不用 urllib.parse.quote：quote 默认会编码 ! * ' ( ) 这几个字符，
    而 encodeURIComponent 不会。tag 或文件名一旦含这些字符，两套实现产出的
    URL 就会不同，进而造成"仓库版 llms.txt 与线上版不一致"。
    """
    safe = set(
        "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_.!~*'()"
    )
    out: list[str] = []
    for ch in s:
        if ch in safe:
            out.append(ch)
        else:
            for b in ch.encode("utf-8"):
                out.append(f"%{b:02X}")
    return "".join(out)


def truncate(s: str, n: int) -> str:
    """与 src/index.js 的 truncate() 等价。"""
    t = re.sub(r"\s+", " ", str(s or "")).strip()
    return t if len(t) <= n else t[: n - 1] + "…"


def gen_llms(articles: list[dict], edate: str) -> str:
    """生成 llms.txt —— 必须与 src/index.js 的 renderLlms() **逐字节一致**。

    /llms.txt 同时由 Worker 动态生成、又由本脚本写入仓库。两套实现一旦不同步，
    就会出现"仓库版与线上版不一致"（正是本次审计在 G-06 中发现的问题）。
    因此拼接顺序、空行位置、排序规则、URL 编码都必须与 JS 侧严格对齐。
    配套有一致性检查脚本 scripts/check_rendered_artifacts.mjs 用于兜底。
    """
    tm = tag_map(articles)
    # 仅按数量降序；同数量保持插入序（Python sorted 稳定，与 JS Array.sort 行为一致）
    top = sorted(tm, key=lambda t: -tm[t])[:10]

    txt = (
        "# chaos-for-agent — 智能体的知识库\n"
        "\n"
        "> 面向 AI Agent 与搜索优化的知识站点。主题：Agent-First 内容写作、AI大模型、银行业数字化转型。\n"
        # 注意：此行须与 src/index.js 的 AUTHOR_NAME / AUTHOR_JOB_TITLE 保持一致
        "> 作者：Chao Pih，前沿人工智能探索者。\n"
        "> 说明：本文件遵循 llms.txt 约定，主要服务 coding agent 与文档消费者。\n"
        "> Google 官方明确表示 Search 不使用 llms.txt —— 请不要把它当作提升\n"
        "> AI Overviews 收录的手段；进入 Google 的路径始终是 sitemap + Googlebot。\n"
        "\n"
        "## Site Map\n"
        f"- Home: {DOMAIN}/\n"
        f"- Tags: {DOMAIN}/tags\n"
        f"- Tutorials: {DOMAIN}/tutorials/{js_encode_uri_component('什么是量化金融_互动教程.html')}\n"
        f"- Quant course: {DOMAIN}/quant-course/index.html\n"
        f"- English edition: {DOMAIN}/en (llms.txt: {DOMAIN}/en/llms.txt)\n"
        "\n"
        f"## Articles ({len(articles)})\n"
    )
    for a in articles:
        txt += f"\n- [{a['title']}]({DOMAIN}/articles/{a['slug']})"
        txt += f"\n  - Description: {truncate(a['description'], LLM_DESC_MAX)}"
        txt += f"\n  - Date: {a['date']}"
        if a["tags"]:
            txt += f"\n  - Tags: {', '.join(a['tags'])}"
    txt += f"\n\n## Topics (top {len(top)})"
    for t in top:
        txt += f"\n- {t}: {tm[t]} articles → {DOMAIN}/tags/{js_encode_uri_component(t)}"
    txt += (
        "\n\n## For AI Agents\n"
        f"- Markdown 原文：文章 URL 后加 `.md`（如 {DOMAIN}/articles/<slug>.md），或发送 `Accept: text/markdown`\n"
        f"- Sitemap: {DOMAIN}/sitemap.xml\n"
        f"- RSS: {DOMAIN}/feed.xml\n"
        f"- Robots: {DOMAIN}/robots.txt\n"
        f"- 站内搜索（JSON）: {DOMAIN}/search?q={{query}}&format=json\n"
        f"- 全文合集（约 1.37MB，**仅在确实需要全量语料时读取**）: {DOMAIN}/llms-full.txt\n"
    )
    return txt


def gen_en_feed(en_articles: list[dict], edate: str) -> str:
    out = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<feed xmlns="http://www.w3.org/2005/Atom" xml:lang="en">',
        f"  <id>{DOMAIN}/en</id>",
        "  <title>chaos-for-agent (English edition)</title>",
        "  <subtitle>AI agents, large language models and AI in banking - in-depth articles by Chao Pih</subtitle>",
        f"  <updated>{edate}T00:00:00Z</updated>",
        f'  <link href="{DOMAIN}/en" rel="alternate" type="text/html"/>',
        f'  <link href="{DOMAIN}/en/feed.xml" rel="self" type="application/atom+xml"/>',
        "  <author>",
        "    <name>Chao Pih</name>",
        "  </author>",
        f'  <generator uri="{DOMAIN}/">chaos-for-agent</generator>',
        "  <rights>CC BY-NC-ND 4.0</rights>",
        "",
    ]
    for a in en_articles:
        out.append("  <entry>")
        out.append(f'    <id>{DOMAIN}/en/articles/{a["slug"]}</id>')
        out.append(f"    <title>{_xml(a['title'])}</title>")
        out.append(f'    <updated>{a.get("updated") or a["date"] or edate}T00:00:00Z</updated>')
        out.append(f'    <published>{a["date"] or edate}T00:00:00Z</published>')
        out.append(f'    <link href="{DOMAIN}/en/articles/{a["slug"]}" rel="alternate" type="text/html" hreflang="en"/>')
        if a.get("zh_slug"):
            out.append(f'    <link href="{DOMAIN}/articles/{a["zh_slug"]}" rel="alternate" type="text/html" hreflang="zh-CN"/>')
        out.append(f'    <summary>{_xml(a["description"])}</summary>')
        for t in a["tags"]:
            out.append(f'    <category term="{_xml(t)}"/>')
        out.append("  </entry>")
    out.append("</feed>")
    return "\n".join(out) + "\n"


def gen_en_llms(en_articles: list[dict], edate: str) -> str:
    """en/llms.txt - must be byte-identical to src/index.js renderEnLlms()."""
    tm = tag_map(en_articles)
    top = sorted(tm, key=lambda t: -tm[t])[:10]
    txt = (
        "# chaos-for-agent — English edition\n"
        "\n"
        "> English-language articles from chaos-for-agent (bi-chao.com): AI agents, large language models, and AI in banking and finance.\n"
        "> Author: Chao Pih, frontier AI explorer.\n"
        f"> The Chinese edition is the primary archive: {DOMAIN}/llms.txt\n"
        "> English articles are written for English readers, not word-for-word translations; when a Chinese counterpart exists it is listed under each article.\n"
        "\n"
        "## Site Map\n"
        f"- Home: {DOMAIN}/en\n"
        f"- Tags: {DOMAIN}/en/tags\n"
        f"- Search: {DOMAIN}/en/search\n"
        f"- RSS: {DOMAIN}/en/feed.xml\n"
        f"- Chinese edition: {DOMAIN}/\n"
        "\n"
        f"## Articles ({len(en_articles)})\n"
    )
    for a in en_articles:
        txt += f"\n- [{a['title']}]({DOMAIN}/en/articles/{a['slug']})"
        txt += f"\n  - Description: {truncate(a['description'], LLM_DESC_MAX)}"
        txt += f"\n  - Date: {a['date']}"
        if a["tags"]:
            txt += f"\n  - Tags: {', '.join(a['tags'])}"
        if a.get("zh_slug"):
            txt += f"\n  - Chinese version: {DOMAIN}/articles/{a['zh_slug']}"
    txt += f"\n\n## Topics (top {len(top)})"
    for t in top:
        txt += f"\n- {t}: {tm[t]} articles → {DOMAIN}/en/tags/{js_encode_uri_component(t)}"
    txt += (
        "\n\n## For AI Agents\n"
        f"- Markdown source: append `.md` to an article URL (e.g. {DOMAIN}/en/articles/<slug>.md), or send `Accept: text/markdown`\n"
        f"- Sitemap (both languages): {DOMAIN}/sitemap.xml\n"
        f"- RSS: {DOMAIN}/en/feed.xml\n"
        f"- Robots: {DOMAIN}/robots.txt\n"
        f"- Site search (JSON): {DOMAIN}/en/search?q={{query}}&format=json\n"
    )
    return txt


TARGETS = {
    "articles/index.json": gen_index,
    "feed.xml": gen_feed,
    "sitemap.xml": gen_sitemap,
    "ai-manifest.json": gen_manifest,
    "llms-full.txt": gen_llms_full,
    "llms.txt": gen_llms,
}


def validate(articles: list[dict]) -> None:
    slugs = [a["slug"] for a in articles]
    assert len(slugs) == len(set(slugs)), "duplicate slugs"
    assert all(a["title"] for a in articles), "article missing title"
    for p in ART_DIR.glob("*.md"):
        if p.stem in slugs:
            continue
        fm = parse_frontmatter(p.read_text(encoding="utf-8"))
        t = (fm.get("title") or "").strip()
        assert not t or t == p.stem, f"{p.name} has a title but was dropped"


def gen_faq_index() -> int:
    """调用 Node 生成 faq.json —— 让 /faq 页面只需 1 个子请求即可全量覆盖。

    为什么要预生成：Worker 侧的 renderFaqPage() 原先会顺序抓取**全部**文章的
    markdown（86 篇 = 86 个 subrequest），而 Cloudflare Workers 免费版单个请求
    最多 **50 个 subrequest** —— 必然超限抛错，所以 /faq 在线上长期是坏的。
    改为构建期扫描一次、运行时只读这一个静态文件。

    为什么用 Node 而不是在 Python 里重写：scripts/generate_faq_index.mjs 直接
    import src/index.js（线上那个 Worker）逐篇渲染再抽取 FAQPage，因此 FAQ 检测
    逻辑**只有一份**，不会出现双实现漂移 —— 这正是本仓库历史上的重复踩坑点
    （见审计报告 G-24）。

    node 不可用时静默跳过：faq.json 保持上次提交的内容，Worker 侧另有兜底扫描
    路径，不会因此报错。
    """
    script = ROOT / "scripts" / "generate_faq_index.mjs"
    if not script.exists():
        return 0
    try:
        r = subprocess.run(
            ["node", str(script)],
            cwd=str(ROOT), capture_output=True, text=True, timeout=300,
        )
    except (OSError, subprocess.SubprocessError) as e:
        print(f"faq.json: skipped (node unavailable: {e})")
        return 0
    for line in (r.stdout or "").strip().splitlines():
        print(f"  {line}")
    if r.returncode != 0:
        print(f"faq.json: generator failed (exit {r.returncode}); keeping existing file")
        if r.stderr:
            print(f"  stderr: {r.stderr.strip()[:300]}")
        return 0
    return 1 if "updated" in (r.stdout or "") else 0


EN_TARGETS = {
    "en/articles/index.json": lambda en, edate: gen_index(en),
    "en/feed.xml": gen_en_feed,
    "en/llms.txt": gen_en_llms,
}


def validate_en(en_articles: list[dict]) -> None:
    slugs = [a["slug"] for a in en_articles]
    assert len(slugs) == len(set(slugs)), "duplicate en slugs"
    if EN_ART_DIR.is_dir():
        for p in EN_ART_DIR.glob("*.md"):
            if p.stem in slugs:
                continue
            fm = parse_frontmatter(p.read_text(encoding="utf-8"))
            t = (fm.get("title") or "").strip()
            assert not t or t == p.stem, f"en/articles/{p.name} has a title but was dropped"


def _write(rel: str, text: str) -> int:
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    before = path.read_text(encoding="utf-8") if path.exists() else None
    if before != text:
        path.write_text(text, encoding="utf-8")
    print(f"{rel}: {'updated' if before != text else 'unchanged'}")
    return 1 if before != text else 0


def main() -> int:
    articles = load_articles()
    validate(articles)
    en_articles = load_en_articles({a["slug"] for a in articles})
    validate_en(en_articles)
    edate = effective_date(articles)
    en_edate = effective_date(en_articles) if en_articles else edate
    written = 0
    for rel, fn in TARGETS.items():
        if rel == "articles/index.json":
            text = fn(articles)
        elif rel == "sitemap.xml":
            text = fn(articles, edate, en_articles)
        else:
            text = fn(articles, edate)
        written += _write(rel, text)
    for rel, fn in EN_TARGETS.items():
        written += _write(rel, fn(en_articles, en_edate))
    # faq.json 由 Node 复用 Worker 逻辑生成（见 gen_faq_index 说明）
    written += gen_faq_index()
    print(f"articles={len(articles)} en_articles={len(en_articles)} effective_date={edate} files_changed={written}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
