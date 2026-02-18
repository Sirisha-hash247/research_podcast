import json
import os
from mutagen.mp3 import MP3
from mutagen.easyid3 import EasyID3

def extract_podcast_metadata(mp3_path):
    if not mp3_path.endswith(".mp3"):
        raise ValueError("Only MP3 files are allowed.")

    audio = MP3(mp3_path)
    id3 = EasyID3(mp3_path)

    metadata = {
        "title": id3.get("title", [None])[0],
        "artist": id3.get("artist", [None])[0],
        "album": id3.get("album", [None])[0],
        "genre": id3.get("genre", [None])[0],
        "date": id3.get("date", [None])[0],
        "duration_seconds": int(audio.info.length),
        "bitrate_kbps": audio.info.bitrate // 1000,
        "sample_rate_hz": audio.info.sample_rate,
        "channels": audio.info.channels,
        "file_size_bytes": os.path.getsize(mp3_path)
    }

    return metadata


if __name__ == "__main__":
    mp3_path = "test.mp3"   # Must match your file name

    data = extract_podcast_metadata(mp3_path)

    print("Podcast Metadata Extracted Successfully ✅")
    print(data)
