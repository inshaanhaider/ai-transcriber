import os
from flask import render_template, request, send_file

from services.audio import extract_audio
from services.transcriber import transcribe_audio
from services.formatter import save_text_to_file

# Get project root directory (one level above app/)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
OUTPUT_FOLDER = os.path.join(BASE_DIR, "outputs")

def register_routes(app):

    @app.route("/")
    def index():
        return render_template("index.html")

    @app.route("/upload", methods=["POST"])
    def upload():
        if "media_file" not in request.files:
            return "No file part", 400

        file = request.files["media_file"]

        if file.filename == "":
            return "No selected file", 400

        os.makedirs(UPLOAD_FOLDER, exist_ok=True)
        os.makedirs(OUTPUT_FOLDER, exist_ok=True)

        input_path = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(input_path)

        # Build output paths
        base_name = os.path.splitext(file.filename)[0]

        output_audio_path = os.path.join(OUTPUT_FOLDER, base_name + ".wav")
        output_text_path = os.path.join(OUTPUT_FOLDER, base_name + ".txt")

        # 1) Extract audio
        extract_audio(input_path, output_audio_path)

        # 2) Transcribe using Whisper
        text = transcribe_audio(output_audio_path)

        # 3) Save text
        save_text_to_file(text, output_text_path)

        # 4) Send file to user
        return send_file(output_text_path, as_attachment=True)
