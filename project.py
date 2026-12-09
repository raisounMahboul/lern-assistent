import sys
import os
import requests
from dotenv import load_dotenv
import re
from pypdf import PdfReader

STOP_WORDS= {"the","a", "an", "and", "or", "to", "of", "is", "are", "what", "how", "in", "on", "why"}
URL = "https://generativelanguage.googleapis.com/v1beta/interactions"
MODEL = "gemini-3.5-flash-lite"


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python project.py notes.txt")

    load_dotenv()
    key = os.getenv("GEMINI_API_KEY")
    if key is None:
        sys.exit("NO Key")

    text = load_notes(sys.argv[1])
    chunks = split_into_chunks(text)
    if not chunks:
        sys.exit("Your notes file is empty")

    while True:
        try:
            question = input("Question: ").strip()
        except EOFError:
            break
        if question.lower() in("","quit"):
            break

        best = find_relevant(chunks, question)
        if not best:
            print("Nothing about this in your notes.")
            continue
        prompt = build_prompt(best, question)
        print(ask_gemini(prompt, key))


def load_notes(path):
    try:
        if path.lower().endswith(".pdf"):
            reader = PdfReader(path)
            pages = []
            for page in reader.pages:
                pages.append(page.extract_text())
            return "\n\n".join(pages)
        else:
            with open(path) as file:
                return file.read()
    except FileNotFoundError:
        sys.exit(f"Could not read {path}")


def split_into_chunks(text):
    parts = text.split("\n\n")
    chunks = []
    for part in parts:
        part = part.strip()
        if part:
            chunks.append(part)
    return chunks

def find_relevant(chunks, question, top=3):
    words = re.findall(r"\w+", question.lower())
    q_words = []
    for w in words:
        if w not in STOP_WORDS:
            q_words.append(w)

    scored = []
    for chunk in chunks:
        chunk_words = re.findall(r"\w+", chunk.lower())
        score = 0
        for w in q_words:
            if w in chunk_words:
                score += 1
        scored.append((score, chunk))

    scored = sorted(scored, key=lambda pair: pair[0], reverse=True)

    result = []
    for score, chunk in scored[:top]:
        if score > 0:
            result.append(chunk)
    return result


def build_prompt(chunks, question):
    notes = "\n\n".join(chunks)
    return (
        "You are a study assistant. Answer the question using ONLY the notes below.\n"
        "If the notes don't contain the answer, say: \"Your notes don't cover this.\"\n"
        "Do not use outside knowledge. Keep the answer short and clear.\n\n"
        f"Notes:\n{notes}\n\n"
        f"Question: {question}"
    )


def ask_gemini(prompt, key):
    headers = {"x-goog-api-key":key, "Content-Type": "application/json", "Api-Revision": "2026-05-20"}
    body = {"model": MODEL, "input":prompt}
    try:
        response = requests.post(URL, headers=headers, json=body, timeout=30)
    except requests.RequestException:
        return "No answer from  the server"
    if response.status_code != 200:
        return f"Error with code: {response.status_code}"
    return response.json()["steps"][1]["content"][0]["text"]


if __name__ == "__main__":
    main()
