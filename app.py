import io

import streamlit as st
from google import genai
from pypdf import PdfReader

MAX_CHARACTERS = 100_000

client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])


def read_file(file):
    data = file.getvalue()
    if file.name.lower().endswith(".pdf"):
        pages = PdfReader(io.BytesIO(data)).pages
        return "\n\n".join(page.extract_text() for page in pages)
    return data.decode("utf-8")


def ask(document, question):
    prompt = f"""Answer the question using only the document below.
If the answer is not in the document, say "I don't know".

Document:
{document}

Question: {question}"""
    result = client.interactions.create(model="gemini-helium", input=prompt)
    return result.output_text


st.title("Ask your document")
st.caption("Don't upload private or personal files. Google may use them to improve its products.")

file = st.file_uploader("Choose a PDF or text file", type=["pdf", "txt"])
if file is None:
    st.stop()

try:
    document = read_file(file)
except Exception:
    st.error("I couldn't read this file. Please try another one.")
    st.stop()

if not document.strip():
    st.error("I found no text in this file. It may be a scan.")
    st.stop()

if len(document) > MAX_CHARACTERS:
    st.error("This file is too long. Please try a shorter one.")
    st.stop()

question = st.text_input("Your question")
if st.button("Ask") and question:
    with st.spinner("Reading..."):
        try:
            answer = ask(document, question)
        except Exception as error:
            print(error)
            st.error("The AI didn't answer. Please wait a minute and try again.")
            st.stop()
    st.write(answer)
