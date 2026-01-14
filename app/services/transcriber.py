import whisper

# Load model once
model = whisper.load_model("base")

def seconds_to_timestamp(seconds: float):
    h = int(seconds // 3600)
    m = int((seconds % 3600) // 60)
    s = int(seconds % 60)
    return f"{h:02d}:{m:02d}:{s:02d}"

def transcribe_audio(audio_path):
    """
    Transcribe audio and return text with timestamps line by line.
    """
    result = model.transcribe(audio_path)

    lines = []
    for segment in result["segments"]:
        start = seconds_to_timestamp(segment["start"])
        text = segment["text"].strip()
        lines.append(f"[{start}] {text}")

    final_text = "\n".join(lines)
    return final_text
