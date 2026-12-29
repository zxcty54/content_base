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
boundaries and, for current affairs, the "Option B is Correct because" MCQ
scaffolding is removed because the post does not show options.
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
CURRENT_AFFAIRS = ROOT / "current_affair"
CONFUSION_BUSTERS = ROOT / "confusion_busters"
TRAP_TO_TRUTH = ROOT / "trap_to_truth"
SCIENCE_STORIES = ROOT / "science_stories"

# The HTML fallback has to fit in one sendMessage (4096 chars after parsing).
MAX_POST_CHARS = 3500
# Visible part of a post, before optional <details> blocks.
MAX_VISIBLE_CHARS = 900
MAX_DETAILS_CHARS = 1200

ROTATION = [
    "confusion_buster",  # Monday
    "trap_to_truth",     # Tuesday
    "science_story",     # Wednesday
    "confusion_buster",  # Thursday
    "trap_to_truth",     # Friday
    "science_story",     # Saturday
    "confusion_buster",  # Sunday
]

KIND_TITLES = {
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
        elif block.kind == "footer":
            parts.append(f"<i>{block.text}</i>")
        elif block.kind == "details":
            if block.items:
                body = "\n".join(item for item in block.items if item)
                parts.append(f"<blockquote><b>{block.summary}</b>\n{body}</blockquote>")
    return "\n\n".join(part for part in parts if part)


# ---------------------------------------------------------------------------
# Current affairs
# ---------------------------------------------------------------------------


def _ca_month_key(data: dict) -> date:
    raw = str(data.get("month", "")).strip()
    for fmt in ("%b %Y", "%B %Y"):
        try:
            parsed = datetime.strptime(raw, fmt)
        except ValueError:
            continue
        return date(parsed.year, parsed.month, 1)
    return date.min


def clean_explanation(raw: str) -> str:
    """Keep the factual sentence, drop the "Option B is Correct because" lead-in."""
    text = str(raw or "").strip()
    bullets = [part.strip(" •\n\t") for part in text.split("•") if part.strip(" •\n\t")]
    chosen = ""
    for bullet in bullets:
        lowered = bullet.lower()
        if "correct because" in lowered and "incorrect because" not in lowered:
            chosen = bullet
            break
    if not chosen and bullets:
        chosen = bullets[0]
    if not chosen:
        chosen = text
    chosen = re.sub(
        r"^Option\s+[A-D]\s+is\s+(?:Correct|Incorrect)\s+because\s*",
        "",
        chosen,
        flags=re.IGNORECASE,
    )
    chosen = " ".join(chosen.split())
    if chosen[:1].islower():
        chosen = chosen[:1].upper() + chosen[1:]
    return chosen


BIHAR_CORE_CATEGORY = "bihar special affairs"


def is_bihar_relevant(row: dict) -> bool:
    """True when a row filed under bihar_questions is really about Bihar.

    The source split is loose: some national rows (RBI repo rate, a UN summit)
    also sit in ``bihar_questions``. A row is kept when it is categorised as
    Bihar affairs or when Bihar is named in the question/explanation. This is
    a scope selector, not a content filter on facts.
    """
    if str(row.get("category", "")).strip().lower() == BIHAR_CORE_CATEGORY:
        return True
    blob = f"{row.get('qe', '')} {row.get('qh', '')} {row.get('e', '')}".lower()
    return "bihar" in blob or "बिहार" in blob


def load_ca_posts(
    scope: str,
    month: str = "",
    all_months: bool = False,
) -> list[ContentPost]:
    """Build current-affairs posts for ``national`` or ``bihar`` scope."""
    scope = scope.strip().lower()
    if scope not in ("national", "bihar"):
        raise ValueError("scope must be 'national' or 'bihar'")

    files: list[tuple[date, Path, dict]] = []
    for path in sorted(CURRENT_AFFAIRS.glob("*.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if not isinstance(data, dict):
            continue
        files.append((_ca_month_key(data), path, data))
    files.sort(key=lambda row: row[0], reverse=True)

    if month:
        needle = month.strip().lower()
        files = [row for row in files if needle in str(row[2].get("month", "")).lower()]
    elif files and not all_months:
        latest = files[0][0]
        files = [row for row in files if row[0] == latest]

    key = f"{scope}_questions"
    posts: list[ContentPost] = []
    for _, path, data in files:
        rows = data.get(key)
        if not isinstance(rows, list):
            continue
        month_label = str(data.get("month", path.stem)).strip()
        skipped = 0
        for number, row in enumerate(rows):
            if not isinstance(row, dict):
                continue
            if scope == "bihar" and not is_bihar_relevant(row):
                skipped += 1
                continue
            question = " ".join(str(row.get("qe", "")).split())
            options = row.get("oe")
            try:
                answer = int(row.get("a"))
            except (TypeError, ValueError):
                continue
            if not question or not isinstance(options, list) or not (0 <= answer < len(options)):
                continue
            category = " ".join(str(row.get("category", "")).split())
            explanation = clip_sentences(clean_explanation(row.get("e", "")), 650)
            meta = " · ".join(part for part in (month_label, category) if part)
            blocks = [
                Block("heading", ("NATIONAL CURRENT AFFAIRS" if scope == "national" else "BIHAR CURRENT AFFAIRS")),
                Block("para", italic(meta)),
                Block("divider"),
                Block("para", bold(question)),
                Block("quote", f"✅ {bold(options[answer])}"),
            ]
            if explanation:
                blocks.append(Block("para", esc(explanation)))
            blocks.append(Block("footer", f"Daily Current Affairs · {month_label}"))
            posts.append(
                ContentPost(
                    kind=f"ca_{scope}",
                    ref=f"current_affair/{scope}/{path.name}#{number}",
                    blocks=blocks,
                )
            )
        if skipped:
            print(
                f"{month_label}: skipped {skipped} national rows filed under bihar_questions",
                file=sys.stderr,
            )
    return posts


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


def build_posts(
    kind: str,
    month: str = "",
    all_months: bool = False,
) -> list[ContentPost]:
    kind = kind.strip().lower()
    if kind == "ca_national":
        return load_ca_posts("national", month=month, all_months=all_months)
    if kind == "ca_bihar":
        return load_ca_posts("bihar", month=month, all_months=all_months)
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
    return ROTATION[day.weekday()]


def pick_post(posts: list[ContentPost], day: date, per_day: int, slot: int) -> ContentPost:
    """Deterministic pick: same day + slot always gives the same post."""
    if not posts:
        raise ValueError("No posts available")
    index = (day.toordinal() * per_day + slot) % len(posts)
    return posts[index]
