# Lern-Assistent
#### Video Demo: (https://youtu.be/DWll8Qp8MNE)
#### Description:

This project answers questions about your own notes using Gemini. You give the program the path to a text file with your notes, and it answers using only that file. I built it because when I study before an exam, I want clear, useful answers that come from my own material.

### How to use it
Run the program with the path to your notes:

    python project.py notes.txt

Then type your question. The program uses your Gemini API key and answers from your notes. Type `quit` to exit.
Before you start, create a `.env` file with your API key (`GEMINI_API_KEY=...`). This keeps the key out of the code, so it stays private and secure.

### How it works
The program splits the notes into paragraphs at every empty line and puts them in a list. Then it compares each paragraph with the words in the question (ignoring common words) and finds the best matches. Only those paragraphs are sent to Gemini, which returns the answer.

### Some decisions I made
- I ignore common words like "the", "is" or "and", because they appear everywhere and would give high scores to the wrong paragraphs.
- I send the top 3 paragraphs, not 1 and not 10. One might miss important information, and too many would use a lot of tokens. Three is a good middle ground.
- If the notes don't contain the answer, the assistant says "Your notes don't cover this." instead of guessing.

### What's next
I want to build a web page for it. I also want to use a better Gemini model, because the free version sometimes fails when the server is full. Maybe later I will pay for API access.

I used an AI assistant for explanations and design hints while building this.
