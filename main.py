import os
import sys
import json

from pdf_metadata import extract_pdf_metadata
from pdf_ocr import extract_text_ocr
from podcast_metadata import extract_podcast_metadata
from podcast_transcription import transcribe_audio


def main():
    if len(sys.argv) < 2:
        print("Please provide a file path.")
        print("Usage: python main.py <file_path>")
        return

    file_path = sys.argv[1]

    if not os.path.exists(file_path):
        print("File not found!")
        return

    os.makedirs("outputs", exist_ok=True)

    # If PDF file
    if file_path.lower().endswith(".pdf"):
        print("Processing PDF file...\n")

        metadata = extract_pdf_metadata(file_path)
        ocr_text = extract_text_ocr(file_path)

        with open("outputs/pdf_metadata.json", "w", encoding="utf-8") as f:
            json.dump(metadata, f, indent=4)

        with open("outputs/pdf_text.json", "w", encoding="utf-8") as f:
            json.dump(ocr_text, f, indent=4)

        print("PDF processing completed successfully!")
        print("Check outputs folder.")

    # If MP3 file
    elif file_path.lower().endswith(".mp3"):
        print("Processing MP3 file...\n")

        metadata = extract_podcast_metadata(file_path)
        transcription = transcribe_audio(file_path)

        with open("outputs/podcast_metadata.json", "w", encoding="utf-8") as f:
            json.dump(metadata, f, indent=4)

        with open("outputs/podcast_transcription.json", "w", encoding="utf-8") as f:
            json.dump(transcription, f, indent=4)

        print("MP3 processing completed successfully!")
        print("Check outputs folder.")

    else:
        print("Unsupported file type. Please provide PDF or MP3.")


# 👇 THIS LINE IS CRITICAL
if __name__ == "__main__":
    main()