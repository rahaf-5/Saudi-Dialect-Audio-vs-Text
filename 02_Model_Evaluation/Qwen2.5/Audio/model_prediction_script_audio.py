import base64
import os
import re
import sys

import openpyxl
import requests

# ---------------- Settings ----------------
SERVER_URL = "http://localhost:9931/v1/chat/completions"   # llama-server's default port
XLSX_PATH = r"C:/Users/xxjom/Desktop/Audio_MCQ_Test_FINAL.csv.xlsx"    # file is read and updated in place
SHEET_NAME = None                                          # None = first sheet
TIMEOUT = 300                                              # seconds per request

SYSTEM_PROMPT = (
    "أنت خبير في اللهجات السعودية. سيُطرح عليك سؤال اختيار من متعدد حول معنى كلمة سعودية. "
    "أجب بحرف الخيار الصحيح فقط (A أو B أو C أو D) بدون أي شرح أو علامات ترقيم."
)

# Force the output to be exactly one of A/B/C/D (llama.cpp GBNF grammar).
# Keeps generation to 1 token. Set to False if your server build rejects it.
USE_GRAMMAR = True
MAX_TOKENS = 4
# ------------------------------------------


def audio_part(path):
    """Build the OpenAI-style input_audio content part from a local audio file."""
    ext = os.path.splitext(path)[1].lstrip(".").lower()
    if ext not in ("wav", "mp3"):
        raise ValueError(f"unsupported audio format '.{ext}' (llama-server accepts wav/mp3)")
    with open(path, "rb") as f:
        data = base64.b64encode(f.read()).decode("ascii")
    return {"type": "input_audio", "input_audio": {"data": data, "format": ext}}


def ask_model(question, options, audio_path):
    text = f"{question}\nA) {options[0]}\nB) {options[1]}\nC) {options[2]}\nD) {options[3]}"
    payload = {
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            # Stateless: every request holds only this one question + its audio,
            # so the context never grows beyond a single item.
            {"role": "user", "content": [audio_part(audio_path), {"type": "text", "text": text}]},
        ],
        "max_tokens": MAX_TOKENS,
        "temperature": 0,
        "stream": False,
    }
    if USE_GRAMMAR:
        payload["grammar"] = "root ::= [ABCD]"

    r = requests.post(SERVER_URL, json=payload, timeout=TIMEOUT)
    r.raise_for_status()
    return r.json()["choices"][0]["message"]["content"].strip()


def clean_answer(text):
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL).strip()
    m = re.search(r"\b([ABCD])\b", text.upper())
    return m.group(1) if m else text  # keep raw text if no letter, so nothing is silently lost


def main():
    wb = openpyxl.load_workbook(XLSX_PATH)
    ws = wb[SHEET_NAME] if SHEET_NAME else wb.worksheets[0]

    headers = [str(c.value).strip() if c.value is not None else "" for c in ws[1]]
    col = {name: i + 1 for i, name in enumerate(headers)}      # 1-based column numbers
    for needed in ("Question", "Audio", "A", "B", "C", "D"):
        if needed not in col:
            sys.exit(f"Column '{needed}' not found. Headers: {headers}")

    out_col = ws.max_column                                     # the last column (Model_Answer)
    total = ws.max_row - 1

    for row in range(2, ws.max_row + 1):                        # skip header row
        question = ws.cell(row, col["Question"]).value
        audio_path = ws.cell(row, col["Audio"]).value
        if not question or not audio_path:
            continue
        if ws.cell(row, out_col).value not in (None, ""):       # already answered -> resume support
            continue

        options = [ws.cell(row, col[k]).value or "" for k in ("A", "B", "C", "D")]
        try:
            answer = clean_answer(ask_model(str(question), options, str(audio_path)))
        except Exception as e:
            print(f"[{row - 1}/{total}] error: {e}", file=sys.stderr)
            continue

        ws.cell(row, out_col).value = answer
        print(f"[{row - 1}/{total}] {answer}")
        wb.save(XLSX_PATH)                                      # save after every row

    wb.save(XLSX_PATH)
    print("Done.")


if __name__ == "__main__":
    main()
