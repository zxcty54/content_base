# Telegram Group Mein Auto MCQ Post — Setup Guide

Ye setup aapke `content_base` ke **8,650+ MCQs** mein se ek-ek karke Telegram group mein bhejta hai.
Do tarike hain:

- **GitHub Actions** — free, server ki zarurat nahi, fixed time par automatic post.
- **Local Python** — turant test karne ke liye, ya apne PC/VPS ke cron se chalane ke liye.

Secrets names: `TELEGRAM_BOT_TOKEN` (ya `TELEGRAM_TOKEN`) aur `TELEGRAM_CHAT_ID`.

Question bank: `revision/static/<subject>/*.json`  
Poster script: `tools/telegram_mcq_bot.py`  
Workflow: `.github/workflows/telegram_mcq.yml`

---

## 1. Telegram Bot banao

1. Telegram mein **@BotFather** kholo.
2. `/newbot` bhejo.
3. Bot ka naam do (jaise `MockTest MCQ Bot`) aur username do (jaise `mocktest_mcq_bot`).
4. BotFather **token** dega, kuch aisa:

   ```
   123456789:AAExampleTokenDoNotShare
   ```

   Ye token password jaisa hai. Kisi ko mat bhejo, GitHub ke alawa kahin save mat karo.

## 2. Bot ko group mein add karo

1. Apne mocktest group mein **Add Members** → apna bot username search karke add karo.
2. Bot ko **Admin** banao (kam se kam "Post Messages" permission).
3. Group mein ek command bhejo:

   ```
   /start@your_bot_username
   ```

   Isse bot ko group ka update mil jayega.

## 3. Chat ID nikaalo

Browser mein ye URL kholo (TOKEN ki jagah apna token):

```
https://api.telegram.org/bot<TOKEN>/getUpdates
```

Response mein aisa block dhundo:

```json
"chat": {
  "id": -1001234567890,
  "title": "My Mock Test Group",
  "type": "supergroup"
}
```

`-100...` wala number hi **chat_id** hai. Private group ka id negative hota hai — ye normal hai.

> Agar `getUpdates` khaali hai: group mein `/start@your_bot_username` bhejo, 5–10 second baad page refresh karo.
> Agar phir bhi na mile: BotFather mein `/setprivacy` → bot select → **Disable** karo, bot ko group se remove karke dobara add karo, phir group mein koi message bhejo.

## 4. GitHub Secrets add karo

Repo: `zxcty54/content_base`

1. **Settings → Secrets and variables → Actions**
2. **New repository secret**:
   - Name: `TELEGRAM_BOT_TOKEN` → Value: BotFather wala token
     (ya `TELEGRAM_TOKEN` — workflow dono naam support karta hai)
   - Name: `TELEGRAM_CHAT_ID` → Value: `-100...` wala number
     (jaise `-1003587597994`)
3. Chaho to **Variables** tab mein optional settings add karo:

   | Variable | Default | Example |
   |---|---|---|
   | `TELEGRAM_SUBJECT` | `all` | `chemistry` ya `chemistry,biology` |
   | `TELEGRAM_MODE` | `text` | `poll` |
   | `TELEGRAM_COUNT` | `1` | `5` (ek run mein 5 MCQ) |
   | `TELEGRAM_DISABLE_NOTIFICATION` | `false` | `true` (silent post) |

   **Token ko Variables mein mat daalo — sirf Secrets mein.**

## 5. Local test (merge se pehle)

Repo folder mein:

```bash
# 0) Token aur group access check karo (koi post nahi hoga)
TELEGRAM_BOT_TOKEN="123456:AA..." TELEGRAM_CHAT_ID="-1003587597994" \
  python3 tools/telegram_mcq_bot.py --check

# 1) Bina post kiye print karke dekho
python3 tools/telegram_mcq_bot.py --dry-run --count 3

# 2) Sirf chemistry ke 2 questions, bina post
TELEGRAM_SUBJECT=chemistry python3 tools/telegram_mcq_bot.py --dry-run --count 2

# 3) Asli post (token aur chat id apne shell mein set karo)
export TELEGRAM_BOT_TOKEN="123456:AA..."
export TELEGRAM_CHAT_ID="-1001234567890"
python3 tools/telegram_mcq_bot.py --count 1
```

Test ke liye `--offset 1`, `--offset 2` use karo — same hour mein dobara chalane par agla question milega.

## 6. Automatic schedule

Workflow mein filhaal 3 posts/day hain:

| IST | UTC cron |
|---|---|
| 08:00 | `30 2 * * *` |
| 13:00 | `30 7 * * *` |
| 19:00 | `30 13 * * *` |

Zyada chahiye to `.github/workflows/telegram_mcq.yml` ke `schedule` mein line add karo.  
Kam chahiye to extra cron lines hata do.

> **Important:** GitHub scheduled workflows **default branch (`main`)** se chalte hain.
> Isliye workflow ko pehle `main` mein merge karna hoga. Merge se pehle aap local script se test kar sakte ho.
> Merge ke baad **Actions → Telegram MCQ Auto Post → Run workflow** se manual test bhi kar sakte ho.

## 7. Kaunse questions jayenge?

- Default: saare 8,650 static MCQs, mixed subjects.
- Sirf ek subject: `TELEGRAM_SUBJECT=chemistry` (ya `biology`, `physics`, `history`, `polity`, `geography`, `economy`, `general_awareness`).
- Do subject: `TELEGRAM_SUBJECT=chemistry,biology`.
- Subtopic: `TELEGRAM_TAG_PREFIX=bio.human_physiology` (topic_tag prefix).
- Repeat nahi: har ghante ka slot ek naya question uthata hai; 8,650 questions par 3 posts/day se lagbhag **7.9 saal** ka cycle hai.

## 8. Text mode vs Poll mode

**Text mode (default)** — ek hi message mein English + Hindi question, options, aur answer **spoiler** mein:

```
📘 Daily MCQ — Chemistry
Q. ...
(हिंदी)
A. ...
B. ...
<tg-spoiler>✅ Answer: B ... 💡 Explanation ...</tg-spoiler>
```

Members pehle khud attempt karke spoiler tap karke answer dekh sakte hain.

**Poll mode** — Telegram ka native quiz poll (anonymous), answer tap karne par sahi/galat batata hai:

```bash
TELEGRAM_MODE=poll python3 tools/telegram_mcq_bot.py --dry-run
```

Poll ki limits (question 300 chars, option 100 chars) se bada question ho to script automatically text message bhej deta hai. Isliye poll mode bhi safe hai.

## 9. Common errors

| Error | Matlab / Fix |
|---|---|
| `401 Unauthorized` | Bot token galat hai — BotFather se dobara copy karo |
| `400 chat not found` | Chat ID galat hai, ya bot group member nahi hai |
| `403 bot is not a member` | Bot ko group mein add + admin banao |
| `400 not enough rights` | Bot ko "Post Messages" permission do |
| `409 Conflict` | Koi doosra process same bot se getUpdates kar raha hai — webhook/purana bot band karo |
| Post nahi hua, exit 0 | `DRY_RUN=true` set hai ya `TELEGRAM_COUNT=0` — check karo |

## 10. Security

- Token sirf **GitHub Secrets** mein rakho, code/JSON mein kabhi nahi.
- Token leak ho jaye to BotFather → `/revoke` → naya token, phir GitHub secret update karo.
- `getUpdates` URL mein token hota hai — screenshot/share mat karo.
