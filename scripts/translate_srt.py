import openai
import os
import json
from pathlib import Path

def translate_text(text, source_lang, target_lang, api_key):
    openai.api_key = api_key
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": f"Translate the following text from {source_lang} to {target_lang}."},
            {"role": "user", "content": text}
        ]
    )
    return response['choices'][0]['message']['content']

def translate_srt(input_srt_path, output_srt_path, config):
    with open(input_srt_path, 'r', encoding='utf-8') as file:
        lines = file.readlines()

    translated_lines = []
    buffer = []

    for line in lines:
        if line.strip().isdigit() or "-->" in line:
            # Append unchanged lines (index and timestamp)
            translated_lines.append(line)
        elif line.strip() == "":
            # Empty line indicates end of a subtitle block
            if buffer:
                original_text = " ".join(buffer)
                translated_text = translate_text(
                    original_text,
                    config['language_settings']['source_language'],
                    config['language_settings']['target_language'],
                    config['openai_api_key']
                )
                translated_lines.append(translated_text + "\n")
                buffer = []
            translated_lines.append(line)
        else:
            # Collect subtitle text lines
            buffer.append(line.strip())

    with open(output_srt_path, 'w', encoding='utf-8') as file:
        file.writelines(translated_lines)

if __name__ == "__main__":
    base_dir = Path(__file__).resolve().parent.parent
    config_path = base_dir / "config/config.json"
    with open(config_path, 'r') as config_file:
        config = json.load(config_file)

    input_folder = base_dir / "chinese_srt"
    output_folder = base_dir / "japanese_srt"

    for srt_file in os.listdir(input_folder):
        if srt_file.endswith(".srt"):
            input_srt_path = input_folder / srt_file
            output_srt_path = output_folder / srt_file
            translate_srt(str(input_srt_path), str(output_srt_path), config)