def save_text_to_file(text, output_txt_path):
    """
    Save transcribed text to a .txt file.
    """
    with open(output_txt_path, "w", encoding="utf-8") as f:
        f.write(text)

    return output_txt_path
