import whisper
import json

def transcribe_audio(mp3_path):
    model = whisper.load_model("base")   # small model for testing
    result = model.transcribe(mp3_path)

    return {
        "language": result["language"],
        "text": result["text"],
        "segments": result["segments"]
    }


if __name__ == "__main__":
    mp3_path = "test.mp3"   # must match your file name

    print("Loading model... please wait ⏳")
    data = transcribe_audio(mp3_path)

    print("Transcription Successful ✅")
    print(data["text"])

    with open("transcription_output.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

    print("JSON file created successfully ✅")
