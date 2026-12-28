# Document Chatbot

Upload a PDF or text file, ask a question, and get an answer based only on that file. If the answer isn't in the document, the chatbot is told to say "I don't know" instead of guessing.

## Features

- Reads PDF and `.txt` files
- Answers questions in plain language
- Shows a clear message for scanned, unreadable or very long files

## How it works

1. The app takes the text out of your file.
2. It sends the text and your question to Google's Gemini model.
3. The model answers using only that text.

## Built with

- Python
- Streamlit (web page)
- Google Gemini API (answers)
- pypdf (reading PDFs)

## Run it yourself

1. Download this project and install what it needs:

   ```
   pip install -r requirements.txt
   ```

2. Get an API key from [Google AI Studio](https://aistudio.google.com/apikey).
3. Create a file named `.streamlit/secrets.toml` with this line, and never upload it to GitHub:

   ```
   GEMINI_API_KEY = "your-key-here"
   ```

4. Start the app:

   ```
   streamlit run app.py
   ```

## Limits

- Files can have up to 100,000 characters of text.
- Scanned PDFs don't work, because they contain pictures of text.
- Answers can be wrong, so check anything important.

## Privacy

Don't upload private or personal files. Their text is sent to Google, which may use it to improve its products.
