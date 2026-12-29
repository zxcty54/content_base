# Telegram Group Mein Auto MCQ Post — Setup Guide

Ye setup aapke `content_base` ke questions ko Telegram group mein **native quiz poll** ke roop mein post karta hai.

Do tarah ka content hai:

| Source | Kya hai | Label |
|---|---|---|
| `pyq` | `pyq/*.json` ke **504 real previous-year questions** (current affairs removed) | `[PYQ • 67th BPSC (2021)]`, `[PYQ • Bihar SI 2021]` |
| `static` | `revision/static/*.json` ke **authored practice questions** | `[Based on PYQ Pattern]` |
| `current_affairs` | `current_affair/*.json` ke monthly CA questions | `[Current Affairs • Dec 2026]` |

> **Important:** static questions par random `2026 / 2025 / 2024` **nahi** lagaya jata.
> Wo naye questions hain, actual PYQ nahi. Galat year likhna group members ko mislead karega.
> Real PYQs par unka **actual exam/year** hi dikhta hai.

- **GitHub Actions** — free, server ki zarurat nahi, fixed time par automatic post.
- **Local Python** — turant test karne ke liye, ya apne PC/VPS ke cron se chalane ke liye.

Har post ke neeche chaar clickable buttons honge:

- **📢 Main Channel** → `https://t.me/free_mocktest_ssc_bpsc`
- **💬 Discussion Group** → `https://t.me/MockTester_Online`
- **🎯 Full Mocks** → `https://www.mocktester.online/p/sectional-test.html`
- **📚 Revision Hub** → `https://www.mocktester.online/p/revision-hub.html`

Secrets names: `TELEGRAM_BOT_TOKEN` (ya `TELEGRAM_TOKEN`), `TELEGRAM_CHAT_ID` (group) aur optional `TELEGRAM_CHANNEL_ID` (channel).

Files:

- Poster script: `tools/telegram_mcq_bot.py`
- Practice workflow: `.github/workflows/telegram_mcq.yml`
- Hourly PYQ workflow: `.github/workflows/telegram_pyq_hourly.yml`
- Current affairs workflow: `.github/workflows/telegram_current_affairs.yml`
- Real PYQ data: `pyq/bpsc_cce_pyq.json`, `pyq/bihar_si_pyq.json`
- Static practice data: `revision/static/<subject>/*.json`
- Current affairs data: `current_affair/<month>_<year>.json`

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

1. Apne mocktest group (`@MockTester_Online`) mein **Add Members** → apna bot username search karke add karo.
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
   - Name: `TELEGRAM_CHAT_ID` → Value: group ka `-100...` number
     (jaise `-1003587597994`)
   - Name: `TELEGRAM_CHANNEL_ID` → Value: channel ka `@username` ya `-100...` ID
     (jaise `@perfectionias`)
     — ye optional hai; set karne par post group + channel dono jagah jayega.
3. Chaho to **Variables** tab mein optional settings add karo:

   | Variable | Default | Example |
   |---|---|---|
   | `TELEGRAM_CHANNEL_ID` | khaali | `@perfectionias` (channel) |
   | `TELEGRAM_SOURCE` | `static` (practice workflow) | `static` / `mix` / `pyq` |
   | `TELEGRAM_PYQ_EVERY` | `3` | mix mode mein har 3rd post real PYQ |
   | `TELEGRAM_SUBJECT` | `all` | `chemistry` ya `chemistry,biology` |
   | `TELEGRAM_MODE` | `poll` | `poll` (tick quiz) ya `text` |
   | `TELEGRAM_COUNT` | `1` | `5` (ek run mein 5 MCQ) |
   | `TELEGRAM_DISABLE_NOTIFICATION` | `false` | `true` (silent post) |

   **Token ko Variables mein mat daalo — sirf Secrets mein.**

## 5. Local test (merge se pehle)

Repo folder mein:

```bash
# 0) Token + group + channel access check (koi post nahi hoga)
TELEGRAM_BOT_TOKEN="123456:AA..." \
TELEGRAM_CHAT_ID="-1003587597994" \
TELEGRAM_CHANNEL_ID="@perfectionias" \
  python3 tools/telegram_mcq_bot.py --check

# 1) Bina post kiye poll preview dekho
python3 tools/telegram_mcq_bot.py --dry-run --count 3

# 2) Sirf real PYQ ka preview
TELEGRAM_SOURCE=pyq python3 tools/telegram_mcq_bot.py --dry-run --count 3

# 3) Sirf chemistry practice ka preview
TELEGRAM_SOURCE=static TELEGRAM_SUBJECT=chemistry \
  python3 tools/telegram_mcq_bot.py --dry-run --count 2

# 4) Sirf current affairs ka preview (latest month)
TELEGRAM_SOURCE=current_affairs \
  python3 tools/telegram_mcq_bot.py --dry-run --count 3

# 5) Asli post (token aur chat id apne shell mein set karo)
export TELEGRAM_BOT_TOKEN="123456:AA..."
export TELEGRAM_CHAT_ID="-1003587597994"
python3 tools/telegram_mcq_bot.py --count 1
```

Test ke liye `--offset 1`, `--offset 2` use karo — same hour mein dobara chalane par agla question milega.

## 6. Automatic schedule — cron-job.org

GitHub ke andar `schedule` **hata diya gaya hai**. Wajah: agar GitHub cron aur cron-job.org dono chalenge to **double post** ho jayega. Ab sirf cron-job.org se `workflow_dispatch` trigger hota hai.

**Paanch content jobs** banao (main channel ke liye), plus do quiz jobs discussion group ke liye:

| Job | Workflow | Schedule (IST) |
|---|---|---|
| `Content CA National AM` | `telegram_content.yml` | 08:30 |
| `Content CA Bihar AM` | `telegram_content.yml` | 08:32 |
| `Content Rotation` | `telegram_content.yml` | 12:30 |
| `Content CA National PM` | `telegram_content.yml` | 18:30 |
| `Content CA Bihar PM` | `telegram_content.yml` | 18:32 |
| `Telegram PYQ Hourly` | `telegram_pyq_hourly.yml` | 09:00–20:00, har ghante |
| `Telegram Practice MCQ` | `telegram_mcq.yml` | 09:30, 13:30, 19:30 |

cron-job.org mein timezone **Asia/Kolkata** select karo.

| Job | Cron |
|---|---|
| Content CA National AM | `30 8 * * *` |
| Content CA Bihar AM | `32 8 * * *` |
| Content Rotation | `30 12 * * *` |
| Content CA National PM | `30 18 * * *` |
| Content CA Bihar PM | `32 18 * * *` |
| PYQ Hourly | `0 9-20 * * *` |
| Practice MCQ | `30 9,13,19 * * *` |

> **Purana CA poll job hata do.** Pehle `telegram_current_affairs.yml` 10:30 aur 18:30 par poll bhejta tha. Wo job delete karo, warna main channel me poll chala jayega. Content workflow uski jagah leta hai.

**12:30 rotation (weekday wise):** Mon Confusion Buster, Tue Trap to Truth, Wed Science Story, Thu Confusion Buster, Fri Trap to Truth, Sat Science Story, Sun Confusion Buster. Rotation day number se chunta hai, isliye retry karne par bhi wahi topic jata hai.

PYQ workflow: 12 posts/day. 495 poll-eligible PYQ hain, isliye cycle lagbhag **41 din** ka hoga.

### cron-job.org request

Method: `POST`

Headers:

```text
Authorization: Bearer github_pat_xxxxxxxx
Accept: application/vnd.github+json
Content-Type: application/json
X-GitHub-Api-Version: 2022-11-28
```

PYQ body:

```json
{"ref":"main","inputs":{"subject":"all","count":"1","offset":"0"}}
```

Practice body:

```json
{"ref":"main","inputs":{"subject":"all","source":"static","mode":"poll","count":"1","offset":"0"}}
```

Content body (kind badal lo har job me):

```json
{"ref":"main","inputs":{"kind":"ca_national","count":"1","offset":"0"}}
```

| Job | `kind` |
|---|---|
| CA National AM/PM | `ca_national` |
| CA Bihar AM/PM | `ca_bihar` |
| 12:30 Rotation | `rotation` |

Manual test ke liye `confusion_buster`, `trap_to_truth` ya `science_story` bhi chal sakte ho.

URL pattern:

```text
https://api.github.com/repos/zxcty54/content_base/actions/workflows/<workflow-file>.yml/dispatches
```

> **Important:** `workflow_dispatch` bhi default branch (`main`) se chalta hai.
> Isliye teeno workflows pehle `main` mein merge hone chahiye. Merge ke baad Actions tab se manual **Run workflow** bhi kar sakte ho.

## 6b. Content posts (main channel, no polls)

`@free_mocktest_ssc_bpsc` par sirf notes/current affairs jate hain — **koi poll nahi**.

- Target: `TELEGRAM_CONTENT_CHAT_ID` (default `@free_mocktest_ssc_bpsc`). Discussion group ko content nahi jata.
- Rendering: pehle `sendRichMessage` (h2, divider, collapsible details). Fail hone par usi content ka `sendMessage` HTML fallback.
- Fallback rules: `400/404` → HTML; `429` → `retry_after` ke baad ek retry; `401/403/5xx`/timeout → resend nahi (duplicate post se bachne ke liye).
- `TELEGRAM_RICH=false` se rich rendering band, seedha HTML.
- **CA = news card, question nahi.** Source `all_current_affairs.json` hai (`title` + 3 `bullets` + `category` + `date` + `exam_tag`), `current_affair/*.json` MCQ bank nahi.
- **Sirf aaj ki news.** `date` field aaj (IST) ke barabar hona chahiye. Purani news kabhi nahi bheji jati — backlog/cycle nahi hai.
- Agar aaj ki news nahi hai to **kuch post nahi hota** aur workflow success rehta hai (`No fresh news for ... — nothing posted`).
- Slot: 08:30 → us din ki pehli news, 18:30 → doosri. Dookhri news na ho to 18:30 skip ho jata hai.
- Duplicate topic ek hi din me ek baar: do cards ek hi story ke lagte hain (title/body similarity) to sirf ek jata hai.
- Bihar me sirf wahi rows aate hain jinka category `Bihar Special Affairs` ho ya headline/bullets me Bihar ka naam ho.
- Test ke liye date override: `TELEGRAM_CONTENT_DATE=2026-12-29`.

Local preview:

```bash
python3 tools/telegram_mcq_bot.py --dry-run --content ca_national
python3 tools/telegram_mcq_bot.py --dry-run --content trap_to_truth
python3 tools/telegram_mcq_bot.py --dry-run --content rotation --print-json
TELEGRAM_CONTENT_DATE=2026-12-29 python3 tools/telegram_mcq_bot.py --dry-run --content ca_bihar
```

## 7. Kaunse questions jayenge?

- **Practice workflow (default):** sirf static practice, label `[Based on PYQ Pattern]`.
- **Hourly workflow:** sirf real PYQ — BPSC CCE + Bihar SI, actual exam/year ke saath.
- **Mix mode (manual):** `TELEGRAM_SOURCE=mix` — har 3rd post real PYQ, baaki practice.
- **Ek subject:** `TELEGRAM_SUBJECT=chemistry` (ya `biology`, `physics`, `history`, `polity`, `geography`, `economy`, `general_awareness`).
- **PYQ exam:** `TELEGRAM_SUBJECT=bpsc` ya `TELEGRAM_SUBJECT=bihar_si`.
- **Subtopic:** `TELEGRAM_TAG_PREFIX=bio.human_physiology` (static topic_tag prefix).
- **Current affairs month:** default newest month. `TELEGRAM_CA_MONTH="Nov 2026"` se purana month, ya `TELEGRAM_CA_ALL=true` se saare months.

Poll mode mein sirf wahi questions aate hain jo Telegram limits mein fit hote hain: **8,310 static + 495 PYQ + latest-month CA**. Text mode mein poora bank available hai.

## 8. Poll format — tick wala quiz + buttons

Default `poll` mode Telegram ka native quiz poll bhejta hai. Har poll ke neeche **Main Channel**, **Discussion Group**, **Full Mocks** aur **Revision Hub** ke clickable buttons hote hain:

```
Question (English + Hindi)

[Based on PYQ Pattern]
```

ya real PYQ ke liye:

```
Question

[PYQ • 67th BPSC (2021)]
```

ya current affairs ke liye:

```
Question (English + Hindi)

[Current Affairs • Dec 2026]
```

Options par tap karte hi sahi/galat dikhta hai. Static questions mein explanation bhi poll answer ke baad aata hai (200 chars tak).

Agar kisi question ke options 100 chars se lambe hain ya question 300 chars se bada hai, script us question ko poll pool se hata deta hai (text fallback tabhi hota hai jab manually poll chuna gaya ho aur question fit na ho).

**Text mode** chahiye to:

```bash
TELEGRAM_MODE=text python3 tools/telegram_mcq_bot.py --dry-run
```

Text mode mein English + Hindi question, options, aur answer `<tg-spoiler>` mein aata hai.

## 9. Scheduled post nahi aa raha?

Pehle check karo ki workflow **run hua ya nahi**:

1. `https://github.com/zxcty54/content_base/actions` kholo
2. `Telegram PYQ Hourly` par click karo
3. Agar runs list khaali hai → GitHub ne workflow start hi nahi kiya; Telegram/token ka issue nahi hai
4. `Run workflow` → `main` → `Run` se manual test karo

Agar manual run bhi start nahi hota:

- **Settings → Actions → General** mein “Allow all actions and reusable workflows” select karo
- Check karo ki Actions enabled hain aur account par billing/verification issue nahi hai
- Scheduled workflows sirf **default branch (`main`)** se chalte hain
- GitHub busy time mein scheduled run 15–30 minute late ho sakta hai

Agar manual run start hota hai lekin fail hota hai, run ke logs mein Telegram error dikhega — token, chat ID, ya bot admin permission.

## 10. Common errors

| Error | Matlab / Fix |
|---|---|
| `401 Unauthorized` | Bot token galat hai — BotFather se dobara copy karo |
| `400 chat not found` | Chat ID galat hai, ya bot group member nahi hai |
| `403 bot is not a member` | Bot ko group mein add + admin banao |
| `400 not enough rights` | Bot ko "Post Messages" permission do |
| `409 Conflict` | Koi doosra process same bot se getUpdates kar raha hai — webhook/purana bot band karo |
| Post nahi hua, exit 0 | `DRY_RUN=true` set hai ya `TELEGRAM_COUNT=0` — check karo |
| Workflow run hi nahi hua | Actions tab kholo; Settings → Actions → General mein Actions allowed hona chahiye |

## 11. Security

- Token sirf **GitHub Secrets** mein rakho, code/JSON mein kabhi nahi.
- Token leak ho jaye to BotFather → `/revoke` → naya token, phir GitHub secret update karo.
- `getUpdates` URL mein token hota hai — screenshot/share mat karo.
