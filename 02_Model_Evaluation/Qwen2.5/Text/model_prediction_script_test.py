import csv
import os
import re
import sys
import requests

# ---------------- Settings ----------------
OLLAMA_URL = "http://localhost:11434/api/chat"   # default Ollama port; change if yours differs
MODEL_NAME = "my-local-model:latest"                   # e.g. "llama3.1:8b" (see `ollama list`)
CSV_PATH = "C:/Users/xxjom/Desktop/MCQ_Questions_Model_Answer.csv"      # file is read and updated in place
TIMEOUT = 120                                    # seconds per request

SYSTEM_PROMPT = (
    "أنت خبير في اللهجات السعودية. سيُطرح عليك سؤال اختيار من متعدد حول معنى كلمة سعودية. "
    "أجب بحرف الخيار الصحيح فقط (A أو B أو C أو D) بدون أي شرح أو علامات ترقيم."
)
# ------------------------------------------


def build_question(row):
    question, a, b, c, d = row[0], row[1], row[2], row[3], row[4]
    return f"{question}\nA) {a}\nB) {b}\nC) {c}\nD) {d}"


def ask_model(user_text):
    payload = {
        "model": MODEL_NAME,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_text},
        ],
        "stream": False,
        "options": {"temperature": 0},
    }
    r = requests.post(OLLAMA_URL, json=payload, timeout=TIMEOUT)
    r.raise_for_status()
    return r.json()["message"]["content"].strip()


def clean_answer(text):
    """Strip <think> blocks (reasoning models) and keep only the letter if one is found."""
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL).strip()
    m = re.search(r"\b([ABCD])\b", text.upper())
    return m.group(1) if m else text  # fall back to raw text so nothing is silently lost


def save(path, rows):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8-sig", newline="") as f:
        csv.writer(f).writerows(rows)
    os.replace(tmp, path)


def main():
    with open(CSV_PATH, "r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))

    total = len(rows) - 1
    for i in range(1, len(rows)):          # skip header row
        row = rows[i]
        if len(row) < 5 or not row[0].strip():
            continue
        row += [""] * (6 - len(row))       # make sure column F exists

        if row[5].strip():                 # already answered -> lets you resume after a stop
            continue

        try:
            row[5] = clean_answer(ask_model(build_question(row)))
        except Exception as e:
            print(f"[{i}/{total}] error: {e}", file=sys.stderr)
            continue

        print(f"[{i}/{total}] {row[5]}")
        save(CSV_PATH, rows)               # save after every row so progress isn't lost

    save(CSV_PATH, rows)
    print("Done.")


if __name__ == "__main__":
    main()
