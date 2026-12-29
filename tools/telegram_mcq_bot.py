#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Post one or more MCQs from revision/static to a Telegram group.

Environment variables:
  TELEGRAM_BOT_TOKEN   required (GitHub Actions secret)
  TELEGRAM_CHAT_ID     required (group/channel numeric id or @username)
  TELEGRAM_SUBJECT     all | chemistry | biology | physics | history | ...
                       comma-separated allowed, default: all
  TELEGRAM_TAG_PREFIX  optional topic_tag prefix filter, e.g. bio. or chemistry.
  TELEGRAM_MODE        text | poll, default: text
  TELEGRAM_COUNT       number of questions to post in this run, default: 1
  TELEGRAM_SLOT_OFFSET integer added to the hourly slot, default: 0
  TELEGRAM_DISABLE_NOTIFICATION  true/false, default: false
  DRY_RUN              true to print instead of calling Telegram

Usage:
  python3 tools/telegram_mcq_bot.py --dry-run
  python3 tools/telegram_mcq_bot.py --count 3
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import os
import random
import sys
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATIC = ROOT / "revision" / "static"
API = "https://api.telegram.org/bot{token}/{method}"
MAX_TEXT = 3900
SLOT_SECONDS = 3600


@dataclass(frozen=True)
class Item:
    subject: str
    path: Path
    number: int
    question: dict


def load_items(subjects: set[str], tag_prefix: str) -> list[Item]:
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
            if len(q["o"]) < 2 or not (0 <= int(q["a"]) < len(q["o"])):
                continue
            if tag_prefix and not str(q.get("topic_tag", "")).startswith(tag_prefix):
                continue
            items.append(Item(subject=subject, path=path, number=number, question=q))
    if not items:
        raise SystemExit("No questions found for the selected filters.")
    # Stable shuffle: same bank + same filters => same order, mixed subjects.
    items.sort(
        key=lambda it: hashlib.sha1(
            f"{it.subject}|{it.path.name}|{it.number}|{it.question['qe']}".encode("utf-8")
        ).hexdigest()
    )
    return items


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
        raise RuntimeError(f"Telegram HTTP {exc.code}: {detail}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Telegram connection error: {exc.reason}") from exc
    if not result.get("ok"):
        raise RuntimeError(f"Telegram error: {result.get('description', result)}")
    return result


def option_lines(options: list[str]) -> str:
    return "\n".join(f"{chr(65 + i)}. {html.escape(str(o))}" for i, o in enumerate(options))


def format_text(item: Item) -> str:
    q = item.question
    answer = int(q["a"])
    correct = html.escape(str(q["o"][answer]))
    explanation = html.escape(str(q.get("e", "")).strip())
    qe = html.escape(str(q["qe"]).strip())
    qh = html.escape(str(q.get("qh", "")).strip())

    header = f"<b>📘 Daily MCQ — {html.escape(item.subject.replace('_', ' ').title())}</b>"
    base = f"{header}\n\n<b>Q.</b> {qe}"
    if qh:
        base += f"\n\n{qh}"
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
        base = f"{header}\n\n<b>Q.</b> {qe}\n\n{option_lines(q['o'])}"
        message = base + answer_block
    if len(message) > MAX_TEXT:
        keep = max(200, MAX_TEXT - len(answer_block) - len(header) - 80)
        base = f"{header}\n\n<b>Q.</b> {qe[:keep].rstrip()}…\n\n{option_lines(q['o'])}"
        message = base + answer_block
    return message[:MAX_TEXT]


def post_text(token: str, chat_id: str, item: Item, silent: bool) -> None:
    payload = {
        "chat_id": chat_id,
        "text": format_text(item),
        "parse_mode": "HTML",
        "disable_web_page_preview": True,
        "disable_notification": silent,
    }
    telegram(token, "sendMessage", payload)


def post_poll(token: str, chat_id: str, item: Item, silent: bool) -> bool:
    """Send a native quiz poll. Returns False when the question does not fit."""
    q = item.question
    question = str(q["qe"]).strip()
    options = [str(o) for o in q["o"]]
    explanation = str(q.get("e", "")).strip()
    if len(question) > 300 or any(len(o) > 100 for o in options):
        return False
    payload = {
        "chat_id": chat_id,
        "question": question,
        "options": options,
        "type": "quiz",
        "correct_option_id": int(q["a"]),
        "is_anonymous": True,
        "allow_multiple_answers": False,
        "disable_notification": silent,
    }
    if explanation:
        payload["explanation"] = explanation[:200]
    telegram(token, "sendPoll", payload)
    return True


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--check", action="store_true", help="Validate bot token and group access without posting")
    parser.add_argument("--count", type=int, default=None)
    parser.add_argument("--offset", type=int, default=None)
    args = parser.parse_args()

    token = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()
    chat_id = os.getenv("TELEGRAM_CHAT_ID", "").strip()
    raw_subjects = os.getenv("TELEGRAM_SUBJECT", "all").strip().lower()
    subjects = set() if raw_subjects in ("", "all", "*") else {
        s.strip() for s in raw_subjects.split(",") if s.strip()
    }
    tag_prefix = os.getenv("TELEGRAM_TAG_PREFIX", "").strip()
    mode = os.getenv("TELEGRAM_MODE", "text").strip().lower()
    silent = os.getenv("TELEGRAM_DISABLE_NOTIFICATION", "false").strip().lower() == "true"
    count = args.count if args.count is not None else int(os.getenv("TELEGRAM_COUNT", "1"))
    offset = args.offset if args.offset is not None else int(os.getenv("TELEGRAM_SLOT_OFFSET", "0"))
    dry_run = args.dry_run or os.getenv("DRY_RUN", "false").strip().lower() == "true"

    if mode not in ("text", "poll"):
        raise SystemExit("TELEGRAM_MODE must be 'text' or 'poll'")
    if count < 1 or count > 20:
        raise SystemExit("TELEGRAM_COUNT must be between 1 and 20")
    if not dry_run and (not token or not chat_id):
        raise SystemExit("TELEGRAM_BOT_TOKEN (or TELEGRAM_TOKEN) and TELEGRAM_CHAT_ID are required.")

    if args.check:
        me = telegram(token, "getMe", {})
        chat = telegram(token, "getChat", {"chat_id": chat_id})
        print(f"Bot OK: @{me['result'].get('username', '?')}")
        print(f"Chat OK: {chat['result'].get('title', '?')} ({chat['result'].get('type', '?')})")
        return 0

    items = load_items(subjects, tag_prefix)
    slot = int(time.time() // SLOT_SECONDS) + offset
    print(f"Bank: {len(items)} questions | subject={raw_subjects} | mode={mode} | slot={slot}")

    for i in range(count):
        item = items[(slot + i) % len(items)]
        q = item.question
        label = f"{item.subject}/{item.path.name}#{item.number}"
        if dry_run:
            print(f"\n--- {label} | answer={q['a']} ---")
            print(format_text(item))
            continue
        try:
            if mode == "poll":
                sent = post_poll(token, chat_id, item, silent)
                if not sent:
                    print(f"Poll limits exceeded, using text for {label}")
                    post_text(token, chat_id, item, silent)
            else:
                post_text(token, chat_id, item, silent)
            print(f"Posted {label}")
        except RuntimeError as exc:
            print(f"Failed {label}: {exc}", file=sys.stderr)
            return 1
        if i + 1 < count:
            time.sleep(3)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
