# -*- coding: utf-8 -*-
"""Remove exact/obvious duplicates from the Tier A static GK set."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "revision" / "static" / "general_awareness"

DROP = {
"Which tree is the National Tree of India?",
"Which fruit is the National Fruit of India?",
"Which flower is the National Flower of India?",
"Which bird is the National Bird of India?",
"Which animal is the National Animal of India?",
"Which song is the National Song of India?",
"Which river is the National River of India?",
"Who was the first President of India?",
"Who was the first woman President of India?",
"Who was the first Prime Minister of India?",
"Who was the first woman Prime Minister of India?",
"Who was the first Indian to win a Nobel Prize?",
"Which is the largest continent by area?",
"Which is the deepest lake in the world?",
"Which is the smallest country in the world by area?",
"Which is the longest mountain range in the world?",
"Which is the largest state of India by area?",
"Which is the smallest state of India by area?",
"Which is the least populous state of India?",
"Which is the longest river of India?",
"Which is the highest civilian award of India?",
"Which is the highest sporting honour of India?",
"On which date is National Sports Day celebrated in India?",
"On which date is National Science Day celebrated in India?",
"The Durand Cup is associated with which sport?",
"The Thomas Cup is associated with which sport?",
"Wimbledon is played on which surface?",
"How many rings are there in the Olympic symbol?",
"Who is known as the 'Missile Man of India'?",
"Who wrote 'Hind Swaraj'?",
"Who wrote 'Rajatarangini'?",
"Where is the headquarters of the World Trade Organization?",
"Where is the headquarters of the International Labour Organization?",
"Where is the headquarters of the Arab League?",
"Where is the headquarters of UNICEF?",
"Where is the headquarters of UNESCO?",
"Where is the headquarters of Interpol?",
"The Parliament of Japan is called?",
"Which country is NOT a permanent member of the UN Security Council?",
"Where is the headquarters of the International Monetary Fund?",
"Where is the headquarters of the World Health Organization?",
"Where is the headquarters of SAARC?",
"Where is the headquarters of ASEAN?",
"Where is the headquarters of the Commonwealth?",
"Where is the headquarters of the African Union?",
"Where is the headquarters of Amnesty International?",
"Where is the headquarters of the International Committee of the Red Cross?",
"In which year was the United Nations founded?",
"Where is the headquarters of the United Nations?",
"How many member states are currently in the United Nations?",
"How many members are there in the UN Security Council?",
"The Konark Sun Temple is located in which state?",
"Who was the first Indian to travel into space?",
"Which is the highest mountain peak in the world?",
"Which country is the most populous in the world?",
}

for path in sorted(BASE.glob("*.json")):
    data = json.loads(path.read_text(encoding="utf-8"))
    kept = [q for q in data if q["qe"] not in DROP]
    # fix ambiguous Arthashastra options (Chanakya and Kautilya are the same person)
    for q in kept:
        if q["qe"] == "Who is the author of 'Arthashastra'?":
            q["o"] = ["Kalidasa", "Kautilya", "Megasthenes", "Vishnu Sharma"]
            q["a"] = 1
    path.write_text(json.dumps(kept, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(path.name, len(data), "->", len(kept))
