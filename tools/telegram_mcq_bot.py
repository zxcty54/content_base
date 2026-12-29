#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Post MCQs from this repo to a Telegram group as native quiz polls.

Sources
  pyq      real previous-year questions from pyq/*.json, with the actual exam/year
  static   authored questions from revision/static, labelled "Based on PYQ Pattern"
  current_affairs  questions from current_affair/*.json, labelled with the month
  mix      every Nth post is a real PYQ, the rest are static practice (default)

Environment variables
  TELEGRAM_BOT_TOKEN   required (GitHub Actions secret; TELEGRAM_TOKEN also works)
  TELEGRAM_CHAT_ID     required (group numeric id or @username)
  TELEGRAM_CHANNEL_ID  optional channel numeric id or @username
  TELEGRAM_CHAT_IDS    optional comma-separated extra chat ids (group + channel)
  TELEGRAM_SOURCE      mix | static | pyq | current_affairs, default: mix
  TELEGRAM_CONTENT     content-only post for the main channel:
                       ca_daily | ca_national | ca_bihar | rotation |
                       confusion_buster | trap_to_truth | science_story (no polls)
  TELEGRAM_CONTENT_CHAT_ID  target for content posts, default @free_mocktest_ssc_bpsc
  TELEGRAM_CONTENT_OFFSET   shift the content index, default: 0
  TELEGRAM_CONTENT_DATE     news date override YYYY-MM-DD, default: today (IST)
  TELEGRAM_RICH        true to try sendRichMessage, false to force plain HTML
  TELEGRAM_PYQ_EVERY   in mix mode, every Nth post is a PYQ, default: 3
  TELEGRAM_SUBJECT     all | chemistry | biology | ... | bpsc | bihar_si
                       comma-separated allowed, default: all
  TELEGRAM_TAG_PREFIX  optional topic_tag prefix filter for static, e.g. bio.
  TELEGRAM_CA_MONTH    optional current-affairs month, e.g. "Dec 2026" (default newest)
  TELEGRAM_CA_ALL      true to include every current-affairs month, default false
  TELEGRAM_MODE        poll | text, default: poll
  TELEGRAM_COUNT       number of questions to post in this run, default: 1
  TELEGRAM_SLOT_OFFSET integer added to the hourly slot, default: 0
  TELEGRAM_DISABLE_NOTIFICATION  true/false, default: false
  DRY_RUN              true to print instead of calling Telegram

Usage
  python3 tools/telegram_mcq_bot.py --dry-run --count 3
  python3 tools/telegram_mcq_bot.py --dry-run --content ca_national
  python3 tools/telegram_mcq_bot.py --content rotation
  python3 tools/telegram_mcq_bot.py --check
  python3 tools/telegram_mcq_bot.py --count 1
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from datetime import date as date_type, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATIC = ROOT / "revision" / "static"
PYQ = ROOT / "pyq"
BPSC_PYQ = PYQ / "bpsc_cce_pyq.json"
BIHAR_SI_PYQ = PYQ / "bihar_si_pyq.json"
CURRENT_AFFAIRS = ROOT / "current_affair"
API = "https://api.telegram.org/bot{token}/{method}"
sys.path.insert(0, str(Path(__file__).resolve().parent))
from content_posts import (  # noqa: E402
    KIND_TITLES,
    ContentPost,
    build_posts,
    pick_post,
    rotation_kind,
)
MAX_TEXT = 3900
MAX_POLL_QUESTION = 300
MAX_POLL_OPTION = 100
MAX_POLL_EXPLANATION = 200
SLOT_SECONDS = 3600
PROMO_BUTTONS = [
    [
        {"text": "📢 Main Channel", "url": "https://t.me/free_mocktest_ssc_bpsc"},
        {"text": "💬 Discussion Group", "url": "https://t.me/MockTester_Online"},
    ],
    [
        {"text": "🎯 Full Mocks", "url": "https://www.mocktester.online/p/sectional-test.html"},
        {"text": "📚 Revision Hub", "url": "https://www.mocktester.online/p/revision-hub.html"},
    ],
]


@dataclass(frozen=True)
class Item:
    subject: str
    path: Path
    number: int
    question: dict
    label: str = ""
    source: str = "static"


def stable_sort(items: list[Item]) -> list[Item]:
    items.sort(
        key=lambda it: hashlib.sha1(
            f"{it.source}|{it.subject}|{it.path.name}|{it.number}|{it.question['qe']}".encode("utf-8")
        ).hexdigest()
    )
    return items


def load_static_items(subjects: set[str], tag_prefix: str) -> list[Item]:
    items: list[Item] = []
    for path in sorted(STATIC.rglob("*.json")):
        subject = path.parent.name.lower()
        if subjects and subject not in subjects:
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            print(f"skip {path}: {exc}", file=sys.stderr)
            continue
        if not isinstance(data, list):
            continue
        for number, q in enumerate(data):
            if not isinstance(q, dict):
                continue
            if not all(k in q for k in ("qe", "o", "a")) or not isinstance(q["o"], list):
                continue
            if not (2 <= len(q["o"]) <= 10) or not (0 <= int(q["a"]) < len(q["o"])):
                continue
            if tag_prefix and not str(q.get("topic_tag", "")).startswith(tag_prefix):
                continue
            items.append(
                Item(
                    subject=subject,
                    path=path,
                    number=number,
                    question=q,
                    label="Based on PYQ Pattern",
                    source="static",
                )
            )
    return stable_sort(items)


def _ca_month_key(data: dict) -> datetime:
    raw = str(data.get("month", "")).strip()
    for fmt in ("%b %Y", "%B %Y"):
        try:
            return datetime.strptime(raw, fmt)
        except ValueError:
            pass
    raw = str(data.get("generated_at", "")).strip()
    try:
        return datetime.strptime(raw, "%Y-%m-%d %H:%M:%S")
    except ValueError:
        return datetime.min


def load_current_affairs_items(month: str = "", all_months: bool = False) -> list[Item]:
    """Load current-affair MCQs, newest month first.

    By default only the newest month is used, so the feed stays current.
    Set ``TELEGRAM_CA_ALL=true`` to include all months, or pass a month name
    in ``TELEGRAM_CA_MONTH`` (for example ``Dec 2026``).

    The current_affair files store options as ``oe``/``oh`` and answer as an
    integer index; convert them to the bot's ``o``/``a`` shape.
    """
    files: list[tuple[datetime, Path, dict]] = []
    for path in sorted(CURRENT_AFFAIRS.glob("*.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            print(f"skip {path}: {exc}", file=sys.stderr)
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

    items: list[Item] = []
    for _, path, data in files:
        month = str(data.get("month", path.stem)).strip() or path.stem
        for scope, rows in (
            ("national", data.get("national_questions")),
            ("bihar", data.get("bihar_questions")),
        ):
            if not isinstance(rows, list):
                continue
            for number, row in enumerate(rows):
                if not isinstance(row, dict):
                    continue
                stem = str(row.get("qe", "")).strip()
                options = row.get("oe")
                answer = row.get("a")
                if not stem or not isinstance(options, list):
                    continue
                options = [str(o) for o in options]
                if not (2 <= len(options) <= 10):
                    continue
                try:
                    answer_index = int(answer)
                except (TypeError, ValueError):
                    continue
                if not (0 <= answer_index < len(options)):
                    continue
                question = {
                    "qe": stem,
                    "qh": str(row.get("qh", "")).strip(),
                    "o": options,
                    "a": answer_index,
                    "e": str(row.get("e", "")).strip(),
                    "topic_tag": f"current_affairs.{scope}",
                }
                items.append(
                    Item(
                        subject=f"current_affairs_{scope}",
                        path=path,
                        number=number,
                        question=question,
                        label=f"Current Affairs • {month}",
                        source="current_affairs",
                    )
                )
    return items


BPSC_YEARS = {
    "71st": 2025,
    "70th": 2024,
    "69th": 2023,
    "68th": 2022,
    "67th": 2021,
    "66th": 2020,
    "65th": 2019,
    "64th": 2018,
    "63rd": 2017,
}


def bpsc_label(exam: str) -> str:
    exam = exam.strip()
    match = re.match(r"(\d+)(?:st|nd|rd|th)", exam)
    if match:
        year = BPSC_YEARS.get(f"{match.group(1)}{match.group(0)[-2:]}")
        if year and str(year) not in exam:
            return f"PYQ • {exam} ({year})"
    return f"PYQ • {exam}"


def bihar_si_label(paper: str) -> str:
    years: list[str] = []
    for year in re.findall(r"20\d{2}", paper):
        if year not in years:
            years.append(year)
    suffix = f" {'/'.join(years)}" if years else ""
    return f"PYQ • Bihar SI{suffix}"


def load_pyq_items(subjects: set[str]) -> list[Item]:
    if subjects and not ({"pyq", "bpsc", "bihar_si"} & subjects):
        return []
    items: list[Item] = []
    files = [
        (BPSC_PYQ, "bpsc", lambda row: bpsc_label(str(row.get("exam", "BPSC")))),
        (BIHAR_SI_PYQ, "bihar_si", lambda row: bihar_si_label(str(row.get("paper", "Bihar SI")))),
    ]
    for path, subject, label_fn in files:
        if subjects and subject not in subjects and "pyq" not in subjects:
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            print(f"skip {path}: {exc}", file=sys.stderr)
            continue
        if not isinstance(data, list):
            continue
        for number, row in enumerate(data):
            if not isinstance(row, dict):
                continue
            stem = str(row.get("stem", "")).strip()
            options = row.get("options")
            answer = str(row.get("answer", "")).strip()
            if not stem or not isinstance(options, list) or answer not in options:
                continue
            options = [str(o) for o in options]
            if not (2 <= len(options) <= 10):
                continue
            q = {
                "qe": stem,
                "qh": "",
                "o": options,
                "a": options.index(answer),
                "e": "",
                "topic_tag": f"pyq.{subject}",
            }
            items.append(
                Item(
                    subject=subject,
                    path=path,
                    number=number,
                    question=q,
                    label=label_fn(row),
                    source="pyq",
                )
            )
    return stable_sort(items)


def poll_question(item: Item) -> str:
    q = item.question
    english = str(q["qe"]).strip()
    hindi = str(q.get("qh", "")).strip()
    suffix = f"\n\n[{item.label}]" if item.label else ""
    if hindi:
        bilingual = f"{english}\n\n{hindi}{suffix}"
        if len(bilingual) <= MAX_POLL_QUESTION:
            return bilingual
    return f"{english}{suffix}"


def poll_options(item: Item) -> list[str]:
    return [str(o) for o in item.question["o"]]


def poll_ready(item: Item) -> bool:
    return (
        len(poll_question(item)) <= MAX_POLL_QUESTION
        and 2 <= len(poll_options(item)) <= 10
        and all(len(o) <= MAX_POLL_OPTION for o in poll_options(item))
    )


class TelegramError(RuntimeError):
    """Telegram API failure with the HTTP code kept for fallback decisions."""

    def __init__(self, message: str, code: int | None = None, retry_after: int | None = None):
        super().__init__(message)
        self.code = code
        self.retry_after = retry_after


def telegram(token: str, method: str, payload: dict) -> dict:
    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    request = urllib.request.Request(
        API.format(token=token, method=method),
        data=body,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            result = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:500]
        retry_after = None
        try:
            retry_after = json.loads(detail).get("parameters", {}).get("retry_after")
        except json.JSONDecodeError:
            pass
        raise TelegramError(
            f"Telegram HTTP {exc.code}: {detail}", code=exc.code, retry_after=retry_after
        ) from exc
    except urllib.error.URLError as exc:
        # Unknown delivery outcome: never resend blindly.
        raise TelegramError(f"Telegram connection error: {exc.reason}", code=None) from exc
    if not result.get("ok"):
        raise TelegramError(
            f"Telegram error: {result.get('description', result)}",
            code=result.get("error_code"),
            retry_after=result.get("parameters", {}).get("retry_after"),
        )
    return result


def clip(text: str, limit: int) -> str:
    text = text.strip()
    if len(text) <= limit:
        return text
    cut = text[:limit]
    boundary = max(cut.rfind(". "), cut.rfind("? "), cut.rfind("! "))
    if boundary > limit * 0.55:
        return cut[: boundary + 1].strip()
    return cut[: limit - 1].rstrip() + "…"


def option_lines(options: list[str]) -> str:
    return "\n".join(f"{chr(65 + i)}. {html.escape(str(o))}" for i, o in enumerate(options))


def format_text(item: Item) -> str:
    q = item.question
    answer = int(q["a"])
    correct = html.escape(str(q["o"][answer]))
    explanation = html.escape(str(q.get("e", "")).strip())
    qe = html.escape(str(q["qe"]).strip())
    qh = html.escape(str(q.get("qh", "")).strip())
    label = html.escape(item.label)

    if item.source == "pyq":
        header = "<b>📘 Previous Year Question</b>"
    elif item.source == "current_affairs":
        header = "<b>📰 Current Affairs</b>"
    else:
        header = f"<b>📘 Daily MCQ — {html.escape(item.subject.replace('_', ' ').title())}</b>"
    base = f"{header}\n\n<b>Q.</b> {qe}"
    if qh:
        base += f"\n\n{qh}"
    if label:
        base += f"\n\n<i>[{label}]</i>"
    base += f"\n\n{option_lines(q['o'])}"
    answer_block = (
        f"\n\n<tg-spoiler>✅ <b>Answer:</b> {chr(65 + answer)}. {correct}"
        + (f"\n\n💡 {explanation}" if explanation else "")
        + "</tg-spoiler>"
    )

    message = base + answer_block
    if len(message) <= MAX_TEXT:
        return message

    # Trim explanation first, then Hindi, then hard-trim the question.
    overflow = len(message) - MAX_TEXT
    if explanation and len(explanation) > overflow + 40:
        explanation = explanation[: max(0, len(explanation) - overflow - 40)].rstrip() + "…"
        answer_block = (
            f"\n\n<tg-spoiler>✅ <b>Answer:</b> {chr(65 + answer)}. {correct}"
            + (f"\n\n💡 {explanation}" if explanation else "")
            + "</tg-spoiler>"
        )
        message = base + answer_block
    if len(message) > MAX_TEXT and qh:
        base = f"{header}\n\n<b>Q.</b> {qe}"
        if label:
            base += f"\n\n<i>[{label}]</i>"
        base += f"\n\n{option_lines(q['o'])}"
        message = base + answer_block
    if len(message) > MAX_TEXT:
        keep = max(200, MAX_TEXT - len(answer_block) - len(header) - 80)
        base = f"{header}\n\n<b>Q.</b> {qe[:keep].rstrip()}…\n\n{option_lines(q['o'])}"
        message = base + answer_block
    return message[:MAX_TEXT]


def promo_markup() -> dict | None:
    if os.getenv("TELEGRAM_PROMO", "true").strip().lower() == "false":
        return None
    return {
        "inline_keyboard": [
            [dict(button) for button in row] for row in PROMO_BUTTONS
        ]
    }


def parse_chat_ids() -> list[str]:
    values: list[str] = []
    for key in ("TELEGRAM_CHAT_IDS", "TELEGRAM_CHAT_ID", "TELEGRAM_CHANNEL_ID"):
        raw = os.getenv(key, "").strip()
        if raw:
            values.extend(part for part in re.split(r"[,;\s]+", raw) if part)
    unique: list[str] = []
    for chat_id in values:
        if chat_id not in unique:
            unique.append(chat_id)
    return unique


def chat_label(chat_id: str) -> str:
    if chat_id.startswith("@"):
        return f"channel {chat_id}"
    return f"chat ...{chat_id[-4:]}"


def post_text(token: str, chat_id: str, item: Item, silent: bool) -> None:
    payload = {
        "chat_id": chat_id,
        "text": format_text(item),
        "parse_mode": "HTML",
        "disable_web_page_preview": True,
        "disable_notification": silent,
    }
    markup = promo_markup()
    if markup:
        payload["reply_markup"] = markup
    telegram(token, "sendMessage", payload)


def post_poll(token: str, chat_id: str, item: Item, silent: bool) -> bool:
    """Send a native quiz poll. Returns False when Telegram's poll limits do not fit."""
    if not poll_ready(item):
        return False
    q = item.question
    payload = {
        "chat_id": chat_id,
        "question": poll_question(item),
        "options": poll_options(item),
        "type": "quiz",
        "correct_option_id": int(q["a"]),
        "is_anonymous": True,
        "allow_multiple_answers": False,
        "disable_notification": silent,
    }
    explanation = str(q.get("e", "")).strip()
    if explanation:
        payload["explanation"] = clip(explanation, MAX_POLL_EXPLANATION)
    markup = promo_markup()
    if markup:
        payload["reply_markup"] = markup
    telegram(token, "sendPoll", payload)
    return True




# ---------------------------------------------------------------------------
# Content-only posts (main channel, never polls)
# ---------------------------------------------------------------------------

RICH_BROKEN: set[str] = set()
DEFAULT_CONTENT_CHAT = "@free_mocktest_ssc_bpsc"


def content_chat_ids() -> list[str]:
    raw = os.getenv("TELEGRAM_CONTENT_CHAT_ID", "").strip() or DEFAULT_CONTENT_CHAT
    return [part for part in re.split(r"[,;\s]+", raw) if part]


def rich_enabled() -> bool:
    return os.getenv("TELEGRAM_RICH", "true").strip().lower() != "false"


def content_payload(post: ContentPost, chat_id: str, silent: bool, rich: bool) -> dict:
    if rich:
        payload = {
            "chat_id": chat_id,
            "rich_message": {
                "html": post.rich_html,
                "skip_entity_detection": True,
            },
        }
    else:
        payload = {
            "chat_id": chat_id,
            "text": post.plain_html,
            "parse_mode": "HTML",
            "disable_web_page_preview": True,
        }
    payload["disable_notification"] = silent
    markup = promo_markup()
    if markup:
        payload["reply_markup"] = markup
    return payload


def post_content(token: str, chat_id: str, post: ContentPost, silent: bool) -> str:
    """Send one content post. Rich first, plain HTML as fallback.

    Returns ``"rich"`` or ``"html"`` so the log shows which path was used.
    429 is retried once with the server's retry_after; 400/404 switch that chat
    to plain HTML for the rest of the run; 401/403/5xx/timeout are raised
    because resending could duplicate a post with an unknown outcome.
    """
    if rich_enabled() and chat_id not in RICH_BROKEN:
        payload = content_payload(post, chat_id, silent, rich=True)
        try:
            telegram(token, "sendRichMessage", payload)
            return "rich"
        except TelegramError as exc:
            if exc.code == 429:
                time.sleep(min(int(exc.retry_after or 5), 30))
                telegram(token, "sendRichMessage", payload)
                return "rich"
            if exc.code in (400, 404):
                RICH_BROKEN.add(chat_id)
                print(
                    f"Rich message rejected for {chat_label(chat_id)} "
                    f"(HTTP {exc.code}); using HTML fallback: {exc}",
                    file=sys.stderr,
                )
            else:
                raise
    telegram(token, "sendMessage", content_payload(post, chat_id, silent, rich=False))
    return "html"


def content_day(now: datetime) -> date_type:
    raw = os.getenv("TELEGRAM_CONTENT_DATE", "").strip()
    if not raw:
        return now.date()
    try:
        return datetime.strptime(raw, "%Y-%m-%d").date()
    except ValueError:
        raise SystemExit("TELEGRAM_CONTENT_DATE must look like 2026-12-29")


def run_content(kind: str, dry_run: bool, count: int, offset: int, print_json: bool) -> int:
    ist = timezone(timedelta(hours=5, minutes=30))
    now = datetime.now(ist)
    day = content_day(now)

    if kind not in KIND_TITLES and kind != "rotation":
        raise SystemExit(
            "TELEGRAM_CONTENT must be ca_daily, ca_national, ca_bihar, rotation, "
            "confusion_buster, trap_to_truth or science_story"
        )
    if count < 1 or count > 20:
        raise SystemExit("TELEGRAM_COUNT must be between 1 and 20")

    resolved = rotation_kind(day) if kind == "rotation" else kind
    is_news = resolved in ("ca_national", "ca_bihar")
    is_roundup = resolved == "ca_daily"
    slot_base = 0
    if is_news:
        # 08:30 posts item #0, 18:30 posts item #1 of that day's news.
        slot_base = 1 if now.hour >= 14 else 0

    try:
        posts = build_posts(resolved, day)
    except ValueError as exc:
        raise SystemExit(str(exc))

    if is_roundup:
        print(f"Fresh news for {day.isoformat()} (daily round-up): {len(posts)} post")
        if not posts:
            print(f"No fresh news for {day.isoformat()} — nothing posted.")
            return 0
        chosen = posts[:1]
    elif is_news:
        print(f"Fresh news for {day.isoformat()} ({resolved}): {len(posts)} item(s)")
        if not posts:
            print(f"No fresh news for {day.isoformat()} — nothing posted.")
            return 0
        chosen: list[ContentPost] = []
        for i in range(count):
            index = slot_base + offset + i
            if index >= len(posts):
                print(f"Slot {index} has no fresh news for {day.isoformat()} — skipping.")
                continue
            chosen.append(posts[index])
        if not chosen:
            print(f"No fresh news left for slot {slot_base + offset} — nothing posted.")
            return 0
    else:
        if not posts:
            raise SystemExit(f"No content found for {resolved}")
        chosen = [pick_post(posts, day, 1, offset + i) for i in range(count)]

    targets = content_chat_ids()
    token = os.getenv("TELEGRAM_BOT_TOKEN", "").strip() or os.getenv("TELEGRAM_TOKEN", "").strip()
    silent = os.getenv("TELEGRAM_DISABLE_NOTIFICATION", "false").strip().lower() == "true"

    if not dry_run and not token:
        raise SystemExit("TELEGRAM_BOT_TOKEN (or TELEGRAM_TOKEN) is required for content posts.")

    print(
        f"Content: kind={kind}, resolved={resolved}, day={day.isoformat()}, "
        f"pool={len(posts)}, slot={slot_base}, rich={rich_enabled()}"
    )
    print("Targets: " + ", ".join(chat_label(c) for c in targets))

    failures = 0
    for position, post in enumerate(chosen):
        if dry_run:
            print(
                f"\n--- [{post.kind}] {post.ref} | "
                f"rich={len(post.rich_html)} chars | fallback={len(post.plain_html)} chars ---"
            )
            print("RICH HTML:")
            print(post.rich_html)
            print("\nHTML FALLBACK:")
            print(post.plain_html)
            if print_json:
                print("\nPAYLOAD:")
                print(json.dumps(content_payload(post, targets[0], silent, rich=True), ensure_ascii=False, indent=2))
            continue
        for chat_id in targets:
            try:
                used = post_content(token, chat_id, post, silent)
                print(f"Posted {post.ref} via {used} -> {chat_label(chat_id)}")
            except TelegramError as exc:
                failures += 1
                print(f"Failed {post.ref} -> {chat_label(chat_id)}: {exc}", file=sys.stderr)
        if failures and failures >= len(targets) * (position + 1):
            return 1
        if position + 1 < len(chosen):
            time.sleep(3)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--check", action="store_true", help="Validate bot token and group access without posting")
    parser.add_argument("--count", type=int, default=None)
    parser.add_argument("--offset", type=int, default=None)
    parser.add_argument(
        "--content",
        default=None,
        help="content-only post: ca_daily | ca_national | ca_bihar | rotation | confusion_buster | trap_to_truth | science_story",
    )
    parser.add_argument("--print-json", action="store_true", help="with --dry-run, print the rich payload too")
    args = parser.parse_args()

    token = os.getenv("TELEGRAM_BOT_TOKEN", "").strip() or os.getenv("TELEGRAM_TOKEN", "").strip()
    chat_ids = parse_chat_ids()
    raw_subjects = os.getenv("TELEGRAM_SUBJECT", "all").strip().lower()
    subjects = set() if raw_subjects in ("", "all", "*") else {
        s.strip() for s in raw_subjects.split(",") if s.strip()
    }
    tag_prefix = os.getenv("TELEGRAM_TAG_PREFIX", "").strip()
    source = os.getenv("TELEGRAM_SOURCE", "mix").strip().lower()
    if source == "ca":
        source = "current_affairs"
    mode = os.getenv("TELEGRAM_MODE", "poll").strip().lower()
    pyq_every = int(os.getenv("TELEGRAM_PYQ_EVERY", "3"))
    run_index = int(os.getenv("TELEGRAM_RUN_INDEX", "0") or "0")
    silent = os.getenv("TELEGRAM_DISABLE_NOTIFICATION", "false").strip().lower() == "true"
    count = args.count if args.count is not None else int(os.getenv("TELEGRAM_COUNT", "1"))
    offset = args.offset if args.offset is not None else int(os.getenv("TELEGRAM_SLOT_OFFSET", "0"))
    dry_run = args.dry_run or os.getenv("DRY_RUN", "false").strip().lower() == "true"

    content_kind = (args.content or os.getenv("TELEGRAM_CONTENT", "")).strip().lower()
    if content_kind:
        raw_offset = args.offset
        if raw_offset is None:
            raw_offset = os.getenv("TELEGRAM_CONTENT_OFFSET") or os.getenv("TELEGRAM_SLOT_OFFSET", "0")
        return run_content(
            content_kind,
            dry_run=dry_run,
            count=count,
            offset=int(raw_offset or 0),
            print_json=args.print_json,
        )

    if source not in ("mix", "static", "pyq", "all", "current_affairs"):
        raise SystemExit(
            "TELEGRAM_SOURCE must be 'mix', 'static', 'pyq' or 'current_affairs'"
        )
    if mode not in ("text", "poll"):
        raise SystemExit("TELEGRAM_MODE must be 'text' or 'poll'")
    if count < 1 or count > 20:
        raise SystemExit("TELEGRAM_COUNT must be between 1 and 20")
    if pyq_every < 1:
        raise SystemExit("TELEGRAM_PYQ_EVERY must be at least 1")
    if not dry_run and (not token or not chat_ids):
        raise SystemExit(
            "TELEGRAM_BOT_TOKEN (or TELEGRAM_TOKEN) and at least one of "
            "TELEGRAM_CHAT_ID / TELEGRAM_CHANNEL_ID / TELEGRAM_CHAT_IDS are required."
        )

    if args.check:
        me = telegram(token, "getMe", {})
        print(f"Bot OK: @{me['result'].get('username', '?')}")
        failed = 0
        for chat_id in chat_ids:
            try:
                chat = telegram(token, "getChat", {"chat_id": chat_id})
                print(f"{chat_label(chat_id)} OK: {chat['result'].get('title', '?')} ({chat['result'].get('type', '?')})")
            except RuntimeError as exc:
                failed += 1
                print(f"{chat_label(chat_id)} FAILED: {exc}", file=sys.stderr)
        return 1 if failed else 0

    if source == "all":
        source = "mix"
    ca_month = os.getenv("TELEGRAM_CA_MONTH", "").strip()
    ca_all = os.getenv("TELEGRAM_CA_ALL", "false").strip().lower() == "true"
    ca_items = (
        load_current_affairs_items(month=ca_month, all_months=ca_all)
        if source == "current_affairs"
        else []
    )
    static_items = [] if source in ("pyq", "current_affairs") else load_static_items(subjects, tag_prefix)
    pyq_items = [] if source in ("static", "current_affairs") else load_pyq_items(subjects)

    if mode == "poll":
        static_items = [it for it in static_items if poll_ready(it)]
        pyq_items = [it for it in pyq_items if poll_ready(it)]
        ca_items = [it for it in ca_items if poll_ready(it)]

    if not static_items and not pyq_items and not ca_items:
        raise SystemExit("No questions found for the selected filters.")

    slot = int(time.time() // SLOT_SECONDS) + offset
    print(
        f"Bank: static={len(static_items)}, pyq={len(pyq_items)}, "
        f"current_affairs={len(ca_items)} | "
        f"source={source}, subject={raw_subjects}, mode={mode}, slot={slot}"
    )
    print("Targets: " + ", ".join(chat_label(c) for c in chat_ids))

    def choose(index: int, position: int) -> Item:
        if source == "mix" and pyq_items:
            counter = run_index + position if run_index else index
            use_pyq = (counter % pyq_every) == 0
            pool = pyq_items if use_pyq else static_items
            if not pool:
                pool = static_items or pyq_items
        elif source == "pyq":
            pool = pyq_items
        elif source == "current_affairs":
            pool = ca_items
        else:
            pool = static_items
        return pool[(index) % len(pool)]

    for i in range(count):
        index = slot + i
        item = choose(index, i)
        q = item.question
        ref = f"{item.source}/{item.subject}/{item.path.name}#{item.number}"
        if dry_run:
            print(f"\n--- {ref} | label={item.label} | answer={q['a']} | poll_ready={poll_ready(item)} ---")
            if mode == "poll":
                print("POLL QUESTION:")
                print(poll_question(item))
                print("OPTIONS:", poll_options(item))
            else:
                print(format_text(item))
            continue
        failures = 0
        for chat_id in chat_ids:
            try:
                if mode == "poll":
                    sent = post_poll(token, chat_id, item, silent)
                    if not sent:
                        print(f"Poll limits exceeded, using text for {ref} -> {chat_label(chat_id)}")
                        post_text(token, chat_id, item, silent)
                else:
                    post_text(token, chat_id, item, silent)
                print(f"Posted {ref} | {item.label} -> {chat_label(chat_id)}")
            except RuntimeError as exc:
                failures += 1
                print(f"Failed {ref} -> {chat_label(chat_id)}: {exc}", file=sys.stderr)
        if failures == len(chat_ids):
            return 1
        if i + 1 < count:
            time.sleep(3)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
