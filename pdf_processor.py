from pypdf import PdfReader
from collections import Counter
import re

def extract_text_from_pdf(pdf_file):
    text = ""

    try:
        pdf_reader = PdfReader(pdf_file)

        for page in pdf_reader.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    except Exception as e:
        print(f"Error reading PDF: {e}")

    return text


def generate_basic_summary(text, max_sentences=5):
    sentences = text.split(".")

    summary = ". ".join(sentences[:max_sentences])

    return summary


def extract_keywords(text, top_n=15):
    words = re.findall(r"\b[a-zA-Z]{4,}\b", text.lower())

    stop_words = {
        "this","that","with","from","have","were",
        "their","there","which","using","used",
        "into","also","such","than","these",
        "research","paper","study"
    }

    filtered_words = [
        word for word in words
        if word not in stop_words
    ]

    word_counts = Counter(filtered_words)

    keywords = word_counts.most_common(top_n)

    return keywords


def get_document_statistics(text):
    words = text.split()

    stats = {
        "characters": len(text),
        "words": len(words),
        "sentences": text.count("."),
        "paragraphs": len(text.split("\n"))
    }

    return stats