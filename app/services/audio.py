import os
import subprocess

FFMPEG_PATH = "ffmpeg"  # because ffmpeg is in PATH

def extract_audio(input_path, output_path):
    """
    Extract or convert audio to WAV using FFmpeg.
    """
    command = [
        FFMPEG_PATH,
        "-y",               # overwrite if exists
        "-i", input_path,   # input file
        "-vn",              # no video
        "-acodec", "pcm_s16le",
        "-ar", "16000",     # 16kHz (good for Whisper)
        "-ac", "1",         # mono
        output_path
    ]

    result = subprocess.run(command, capture_output=True, text=True)

    if result.returncode != 0:
        raise RuntimeError(f"FFmpeg failed: {result.stderr}")

    return output_path
