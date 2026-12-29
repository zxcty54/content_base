#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Content-only posts for the main Telegram channel.

The main channel ``@free_mocktest_ssc_bpsc`` gets notes and current affairs
only -- never quiz polls. This module turns the repo JSON sources into a
neutral block structure, then renders that same structure twice:

* ``render_rich``  -> HTML for ``sendRichMessage`` (h2, hr, details, footer)
* ``render_plain`` -> HTML for ``sendMessage`` (bold headings, blockquotes)

Both renderers use the exact same content, so the fallback can never drift.

Nothing here rewrites facts from the JSON. Text is only trimmed at sentence
boundaries. Current affairs come from the ``all_current_affairs.json`` news
cards (headline + bullets) and only for the requested day -- old news is never
posted, so a day without fresh news simply has no post.
"""
from __future__ import annotations

import html
import json
import re
import sys
from dataclasses import dataclass, field
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFUSION_BUSTERS = ROOT / "confusion_busters"
TRAP_TO_TRUTH = ROOT / "trap_to_truth"
SCIENCE_STORIES = ROOT / "science_stories"

# The HTML fallback has to fit in one sendMessage (4096 chars after parsing).
MAX_POST_CHARS = 3500
# The daily content rotation alternates between these two pools. Science
# Stories and wonder_science are intentionally not scheduled.
ROTATION = ["confusion_buster", "trap_to_truth"]

KIND_TITLES = {
    "ca_daily": "Daily CA round-up",
    "ca_national": "CA National",
    "ca_bihar": "CA Bihar",
    "confusion_buster": "Confusion Buster",
    "trap_to_truth": "Trap to Truth",
    "science_story": "Science Story",
}


def esc(text: object) -> str:
    """Escape dynamic text, keeping quotes readable in Telegram."""
    return html.escape(str(text).strip(), quote=False)


def bold(text: object) -> str:
    value = esc(text)
    return f"<b>{value}</b>" if value else ""


def italic(text: object) -> str:
    value = esc(text)
    return f"<i>{value}</i>" if value else ""


def clip_sentences(text: str, limit: int) -> str:
    """Trim at a sentence boundary, never in the middle of a thought."""
    text = " ".join(str(text).split())
    if len(text) <= limit:
        return text
    cut = text[:limit]
    boundary = max(cut.rfind(". "), cut.rfind("? "), cut.rfind("! "), cut.rfind("। "))
    if boundary > limit * 0.5:
        return cut[: boundary + 1].strip()
    boundary = cut.rfind(" ")
    return (cut[:boundary].strip() if boundary > 0 else cut.strip()) + "…"


# ---------------------------------------------------------------------------
# Neutral block structure
# ---------------------------------------------------------------------------


@dataclass
class Block:
    kind: str  # heading | subheading | para | quote | divider | footer | details
    text: str = ""
    summary: str = ""
    items: list[str] = field(default_factory=list)


@dataclass
class ContentPost:
    kind: str
    ref: str
    blocks: list[Block]

    def _cap(self, limit: int) -> list[Block]:
        """Drop optional detail blocks until the rendered HTML fits."""
        blocks = list(self.blocks)
        while blocks and len(render_plain(blocks)) > limit:
            removable = [i for i, b in enumerate(blocks) if b.kind == "details"]
            if not removable:
                break
            blocks.pop(removable[-1])
        return blocks

    @property
    def plain_html(self) -> str:
        return render_plain(self._cap(MAX_POST_CHARS))

    @property
    def rich_html(self) -> str:
        return render_rich(self._cap(MAX_POST_CHARS))


def render_rich(blocks: list[Block]) -> str:
    parts: list[str] = []
    for block in blocks:
        if block.kind == "heading":
            parts.append(f"<h2>{block.text}</h2>")
        elif block.kind == "subheading":
            parts.append(f"<h4>{block.text}</h4>")
        elif block.kind == "para":
            parts.append(f"<p>{block.text}</p>")
        elif block.kind == "quote":
            parts.append(f"<blockquote>{block.text}</blockquote>")
        elif block.kind == "divider":
            parts.append("<hr/>")
        elif block.kind == "bullets":
            items = "".join(f"<li>{item}</li>" for item in block.items if item)
            if items:
                parts.append(f"<ul>{items}</ul>")
        elif block.kind == "footer":
            parts.append(f"<footer>{block.text}</footer>")
        elif block.kind == "details":
            body = "".join(f"<p>{item}</p>" for item in block.items if item)
            if body:
                parts.append(f"<details><summary>{block.summary}</summary>{body}</details>")
    return "".join(parts)


def render_plain(blocks: list[Block]) -> str:
    parts: list[str] = []
    for block in blocks:
        if block.kind == "heading":
            parts.append(f"<b>{block.text}</b>")
        elif block.kind == "subheading":
            parts.append(f"<b>{block.text}</b>")
        elif block.kind == "para":
            parts.append(block.text)
        elif block.kind == "quote":
            parts.append(f"<blockquote>{block.text}</blockquote>")
        elif block.kind == "divider":
            parts.append("────────────")
        elif block.kind == "bullets":
            text = "\n".join(f"• {item}" for item in block.items if item)
            if text:
                parts.append(text)
        elif block.kind == "footer":
            parts.append(f"<i>{block.text}</i>")
        elif block.kind == "details":
            if block.items:
                body = "\n".join(item for item in block.items if item)
                parts.append(f"<blockquote><b>{block.summary}</b>\n{body}</blockquote>")
    return "\n\n".join(part for part in parts if part)


# ---------------------------------------------------------------------------
# Current affairs (news cards, strictly today)
# ---------------------------------------------------------------------------

NEWS_FILE = ROOT / "all_current_affairs.json"
NEWS_SCOPE_KEY = {"national": "national_news", "bihar": "bihar_news"}
BIHAR_CORE_CATEGORY = "bihar special affairs"
NEWS_DATE_FORMAT = "%d %b %Y"

STOPWORDS = {
    "the", "and", "for", "with", "from", "that", "this", "these", "those",
    "are", "was", "were", "will", "has", "have", "had", "its", "his", "her",
    "into", "over", "under", "after", "before", "amid", "said", "says",
}


def parse_news_date(raw: object) -> date | None:
    text = " ".join(str(raw or "").split())
    if not text:
        return None
    try:
        return datetime.strptime(text, NEWS_DATE_FORMAT).date()
    except ValueError:
        return None


def _tokens(text: object) -> set[str]:
    words = re.findall(r"[a-z0-9]+", str(text or "").lower())
    return {word for word in words if len(word) > 2 and word not in STOPWORDS}


def _jaccard(left: set[str], right: set[str]) -> float:
    if not left or not right:
        return 0.0
    return len(left & right) / len(left | right)


def same_story(first: dict, second: dict) -> bool:
    """True when two cards describe the same news (e.g. two PM-Kisan cards)."""
    if _jaccard(_tokens(first.get("title")), _tokens(second.get("title"))) >= 0.5:
        return True
    return _jaccard(
        _tokens(" ".join(first.get("bullets") or [])),
        _tokens(" ".join(second.get("bullets") or [])),
    ) >= 0.4


def _news_order(row: dict) -> tuple[int, int]:
    match = re.match(r"^[a-z]+_(\d+)$", str(row.get("id", "")).strip(), re.IGNORECASE)
    if match:
        return (0, int(match.group(1)))
    return (1, -int(row.get("timestamp") or 0))


def is_bihar_relevant(row: dict) -> bool:
    """True when a row filed under bihar_news is really about Bihar.

    The generator also drops some national stories (RBI, a UN summit) into the
    Bihar list. A row is kept when it is categorised as Bihar affairs or when
    Bihar is named in the headline/bullets.
    """
    if str(row.get("category", "")).strip().lower() == BIHAR_CORE_CATEGORY:
        return True
    blob = f"{row.get('title', '')} {' '.join(row.get('bullets') or [])}".lower()
    return "bihar" in blob or "बिहार" in blob


def _load_news_data() -> dict:
    try:
        data = json.loads(NEWS_FILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"cannot read {NEWS_FILE}: {exc}", file=sys.stderr)
        return {}
    return data if isinstance(data, dict) else {}


def _fresh_rows(scope: str, day: date, data: dict) -> list[dict]:
    rows = data.get(NEWS_SCOPE_KEY[scope])
    if not isinstance(rows, list):
        return []
    fresh = [
        row
        for row in rows
        if isinstance(row, dict)
        and parse_news_date(row.get("date")) == day
        and str(row.get("title", "")).strip()
        and (scope != "bihar" or is_bihar_relevant(row))
    ]
    # ids are assigned in generation order (nat_001, nat_002 ...), so sorting by
    # id keeps the selection stable when more news for the same date arrives
    # later in the day: a new batch appends higher ids at the end.
    fresh.sort(key=_news_order)

    unique: list[dict] = []
    for row in fresh:
        if any(same_story(row, kept) for kept in unique):
            continue
        unique.append(row)
    return unique


def _news_item_blocks(row: dict, bullet_limit: int) -> list[Block]:
    bullets = [
        esc(clip_sentences(bullet, bullet_limit))
        for bullet in (row.get("bullets") or [])
        if str(bullet).strip()
    ]
    blocks = [Block("para", bold(row.get("title", "")))]
    if bullets:
        blocks.append(Block("bullets", items=bullets[:1]))
    return blocks


def load_news_posts(scope: str, day: date) -> list[ContentPost]:
    """Build one post per news card for exactly ``day``. Old news is never used."""
    scope = scope.strip().lower()
    if scope not in NEWS_SCOPE_KEY:
        raise ValueError("scope must be 'national' or 'bihar'")
    data = _load_news_data()
    posts: list[ContentPost] = []
    for row in _fresh_rows(scope, day, data):
        category = " ".join(str(row.get("category", "")).split())
        meta = " · ".join(part for part in (day.strftime(NEWS_DATE_FORMAT), category) if part)
        bullet_limit = 260
        blocks = [
            Block(
                "heading",
                "NATIONAL CURRENT AFFAIRS" if scope == "national" else "BIHAR CURRENT AFFAIRS",
            ),
            Block("para", italic(meta)),
            Block("divider"),
            *_news_item_blocks(row, bullet_limit),
        ]
        exam_tag = clip_sentences(row.get("exam_tag", ""), 90)
        blocks.append(Block("footer", f"🎯 {esc(exam_tag)}" if exam_tag else "Daily Current Affairs"))
        posts.append(
            ContentPost(
                kind=f"ca_{scope}",
                ref=f"all_current_affairs/{scope}#{row.get('id', '?')}",
                blocks=blocks,
            )
        )
    return posts


ROUNDUP_BUDGET = 3800


def _roundup_item(row: dict, with_bullet: bool) -> list[Block]:
    blocks = [Block("para", bold(row.get("title", "")))]
    if with_bullet:
        bullets = [str(b).strip() for b in (row.get("bullets") or []) if str(b).strip()]
        if bullets and len(bullets[0]) <= 240:
            blocks.append(Block("bullets", items=[esc(bullets[0])]))
    return blocks


def _assemble_roundup(
    sections: list[tuple[str, list[dict]]],
    date_label: str,
    with_bullets: bool,
) -> tuple[list[Block], int]:
    footer = Block("footer", f"Daily Current Affairs · {date_label}")
    blocks: list[Block] = [
        Block("heading", "DAILY CURRENT AFFAIRS"),
        Block("para", italic(f"{date_label} · National + Bihar")),
        Block("divider"),
    ]
    included = 0
    for label, rows in sections:
        if not rows:
            continue
        section: list[Block] = [Block("subheading", label)]
        for row in rows:
            item = _roundup_item(row, with_bullets)
            if len(render_plain(blocks + section + item + [footer])) > ROUNDUP_BUDGET:
                continue
            section.extend(item)
            included += 1
        if len(section) > 1:
            blocks.extend(section)
    blocks.append(footer)
    return blocks, included


def load_daily_news_post(day: date) -> list[ContentPost]:
    """One evening round-up with every news card of ``day`` (national + Bihar).

    First try headline + first bullet for every item. If the day is too busy,
    fall back to headlines only so that the whole day still fits in one message.
    Bullets are never cut mid-sentence.
    """
    data = _load_news_data()
    sections = [
        ("NATIONAL", _fresh_rows("national", day, data)),
        ("BIHAR", _fresh_rows("bihar", day, data)),
    ]
    total = sum(len(rows) for _, rows in sections)
    if not total:
        return []

    date_label = day.strftime(NEWS_DATE_FORMAT)
    blocks: list[Block] = []
    included = 0
    for with_bullets in (True, False):
        blocks, included = _assemble_roundup(sections, date_label, with_bullets)
        if included == total:
            break

    if included < total:
        print(
            f"round-up: {total - included} headline(s) left out to stay under the "
            f"{ROUNDUP_BUDGET}-char message limit",
            file=sys.stderr,
        )
    return [
        ContentPost(
            kind="ca_daily",
            ref=f"all_current_affairs/daily#{day.isoformat()}",
            blocks=blocks,
        )
    ]


# ---------------------------------------------------------------------------
# Confusion Busters / Trap to Truth / Science Stories
# ---------------------------------------------------------------------------


def _source_parts(path: Path, root: Path) -> tuple[str, str]:
    """Return (subject, chapter) from the folder layout root/subject/chapter/file."""
    parts = path.relative_to(root).parts
    subject = parts[0].replace("_", " ").title() if parts else "General Studies"
    chapter = parts[1].replace("_", " ").title() if len(parts) > 2 else ""
    return subject, chapter


def load_confusion_buster_posts() -> list[ContentPost]:
    posts: list[ContentPost] = []
    for path in sorted(CONFUSION_BUSTERS.rglob("*.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if not isinstance(data, dict):
            continue
        title = " ".join(str(data.get("title_en", "")).split())
        if not title:
            continue
        subject, chapter = _source_parts(path, CONFUSION_BUSTERS)
        meta = " · ".join(part for part in (subject, chapter) if part)

        blocks = [
            Block("heading", "CONFUSION BUSTER"),
            Block("para", italic(meta)),
            Block("divider"),
            Block("para", bold(title)),
            Block(
                "para",
                f"🔹 {bold(data.get('pair_a_en', ''))}\n🔹 {bold(data.get('pair_b_en', ''))}",
            ),
        ]

        rows = data.get("comparison_rows") or []
        for row in rows[:2]:
            if not isinstance(row, dict):
                continue
            blocks.append(
                Block(
                    "para",
                    f"{bold(row.get('criteria', ''))}\n{esc(row.get('a', ''))}\n{esc(row.get('b', ''))}",
                )
            )

        alerts = [str(a).strip() for a in (data.get("exception_alerts") or []) if str(a).strip()]
        if alerts:
            blocks.append(Block("quote", f"⚠️ {esc(alerts[0])}"))

        details: list[str] = []
        for row in rows[2:]:
            if isinstance(row, dict):
                details.append(
                    f"{bold(row.get('criteria', ''))} — {esc(row.get('a', ''))} / {esc(row.get('b', ''))}"
                )
        for alert in alerts[1:]:
            details.append(f"⚠️ {esc(alert)}")
        if data.get("quick_anchor"):
            details.append(f"⚡ {bold('Quick anchor')}: {esc(data['quick_anchor'])}")
        if details:
            blocks.append(Block("details", summary="📖 Aur comparison", items=details[:6]))

        blocks.append(Block("footer", f"Confusion Buster · {subject}"))
        posts.append(
            ContentPost(
                kind="confusion_buster",
                ref=f"confusion_busters/{path.relative_to(CONFUSION_BUSTERS)}",
                blocks=blocks,
            )
        )
    return posts


def load_trap_to_truth_posts() -> list[ContentPost]:
    posts: list[ContentPost] = []
    for path in sorted(TRAP_TO_TRUTH.rglob("*.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if not isinstance(data, dict):
            continue
        theory = data.get("truth_theory") or {}
        hook = " ".join(str(theory.get("hook", "")).split())
        if not hook:
            continue
        subject, chapter = _source_parts(path, TRAP_TO_TRUTH)
        meta = " · ".join(part for part in (subject, chapter) if part)
        title = " ".join(str(data.get("title_en", "")).split())

        blocks = [
            Block("heading", "TRAP TO TRUTH"),
            Block("para", italic(meta)),
            Block("divider"),
            Block("para", bold(hook)),
        ]
        if title:
            blocks.append(Block("para", italic(title)))

        why = clip_sentences(theory.get("why_students_fail", ""), 320)
        if why:
            blocks.append(Block("subheading", "Why students fail"))
            blocks.append(Block("para", esc(why)))

        points = [p for p in (theory.get("core_points") or []) if isinstance(p, dict)]

        traps = [t for t in (data.get("trap_questions") or []) if isinstance(t, dict)]
        if traps:
            trap = traps[0]
            options = trap.get("oe") or trap.get("o") or []
            try:
                answer = int(trap.get("a"))
            except (TypeError, ValueError):
                answer = -1
            if isinstance(options, list) and 0 <= answer < len(options):
                explanation = clip_sentences(trap.get("e", ""), 220)
                question = clip_sentences(trap.get("qe", ""), 180)
                quote = f"{esc(question)}\n✅ {bold(options[answer])}" if question else f"✅ {bold(options[answer])}"
                if explanation:
                    quote += f"\n{esc(explanation)}"
                blocks.append(Block("quote", quote))

        details: list[str] = []
        for point in points:
            details.append(
                f"{bold(point.get('heading', ''))} — {esc(clip_sentences(point.get('body', ''), 260))}"
            )
        if details:
            blocks.append(Block("details", summary="📖 Poora truth", items=details[:6]))

        blocks.append(Block("footer", f"Trap to Truth · {subject}"))
        posts.append(
            ContentPost(
                kind="trap_to_truth",
                ref=f"trap_to_truth/{path.relative_to(TRAP_TO_TRUTH)}",
                blocks=blocks,
            )
        )
    return posts


def load_science_story_posts() -> list[ContentPost]:
    posts: list[ContentPost] = []
    for path in sorted(SCIENCE_STORIES.glob("month-*.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        topics = data.get("topics") if isinstance(data, dict) else data
        if not isinstance(topics, list):
            continue
        for topic in topics:
            if not isinstance(topic, dict):
                continue
            card = topic.get("card") or {}
            detail = topic.get("detail") or {}
            title = " ".join(str(card.get("title", "")).split())
            hook = " ".join(str(card.get("hook", "")).split())
            if not title or not hook:
                continue
            day = topic.get("day", "")
            category = " ".join(str(topic.get("category", "")).split())

            blocks = [
                Block("heading", f"SCIENCE STORY · DAY {day}" if day != "" else "SCIENCE STORY"),
                Block("para", italic(category)),
                Block("divider"),
                Block("para", bold(title)),
                Block("para", esc(hook)),
            ]

            explanations = [e for e in (detail.get("explanation") or []) if isinstance(e, dict)]
            if explanations:
                first = explanations[0]
                if first.get("heading"):
                    blocks.append(Block("subheading", first["heading"]))
                text = clip_sentences(first.get("text", ""), 500)
                if text:
                    blocks.append(Block("para", esc(text)))

            reality = detail.get("reality_check") or {}
            if reality.get("established"):
                blocks.append(
                    Block("quote", f"✅ {bold('Established')}: {esc(reality['established'])}")
                )

            details: list[str] = []
            for explanation in explanations[1:]:
                details.append(
                    f"{bold(explanation.get('heading', ''))} — {esc(clip_sentences(explanation.get('text', ''), 240))}"
                )
            if detail.get("real_world_connection"):
                details.append(f"🌍 {esc(detail['real_world_connection'])}")
            if reality.get("misconception"):
                details.append(f"🚫 {bold('Misconception')}: {esc(reality['misconception'])}")
            if details:
                blocks.append(Block("details", summary="📖 Aur padhein", items=details[:6]))

            blocks.append(Block("footer", f"365 Din, 365 Science Stories · Day {day}"))
            posts.append(
                ContentPost(
                    kind="science_story",
                    ref=f"science_stories/{path.name}#day-{day}",
                    blocks=blocks,
                )
            )
    return posts


# ---------------------------------------------------------------------------
# Selection
# ---------------------------------------------------------------------------


def build_posts(kind: str, day: date) -> list[ContentPost]:
    kind = kind.strip().lower()
    if kind == "ca_national":
        return load_news_posts("national", day)
    if kind == "ca_bihar":
        return load_news_posts("bihar", day)
    if kind == "ca_daily":
        return load_daily_news_post(day)
    if kind == "confusion_buster":
        return load_confusion_buster_posts()
    if kind == "trap_to_truth":
        return load_trap_to_truth_posts()
    if kind == "science_story":
        return load_science_story_posts()
    raise ValueError(
        "kind must be ca_national, ca_bihar, confusion_buster, trap_to_truth or science_story"
    )


def rotation_kind(day: date) -> str:
    """Alternate CB/TTT every day, independent of weekday."""
    return ROTATION[day.toordinal() % len(ROTATION)]


def pick_post(posts: list[ContentPost], day: date, per_day: int, slot: int) -> ContentPost:
    """Deterministic pick: same day + slot always gives the same post."""
    if not posts:
        raise ValueError("No posts available")
    index = (day.toordinal() * per_day + slot) % len(posts)
    return posts[index]
