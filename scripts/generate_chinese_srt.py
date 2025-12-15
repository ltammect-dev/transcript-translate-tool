import os
from pathlib import Path
import whisper
import ffmpeg

def extract_audio(video_path, audio_path):
    ffmpeg.input(video_path).output(audio_path, acodec='pcm_s16le', ac=1, ar='16k').run(overwrite_output=True)

def format_srt(transcription):
    srt_output = []
    for i, segment in enumerate(transcription['segments']):
        start = segment['start']
        end = segment['end']
        text = segment['text']

        start_time = f"{int(start // 3600):02}:{int((start % 3600) // 60):02}:{int(start % 60):02},{int((start % 1) * 1000):03}"
        end_time = f"{int(end // 3600):02}:{int((end % 3600) // 60):02}:{int(end % 60):02},{int((end % 1) * 1000):03}"

        srt_output.append(f"{i + 1}\n{start_time} --> {end_time}\n{text}\n")

    return "\n".join(srt_output)

def generate_subtitles(video_path, output_srt_path, model_name="base"):
    model = whisper.load_model(model_name)
    audio_path = video_path.replace('.mp4', '.wav')
    extract_audio(video_path, audio_path)

    result = model.transcribe(audio_path, language='zh')
    srt_content = format_srt(result)

    with open(output_srt_path, 'w', encoding='utf-8') as srt_file:
        srt_file.write(srt_content)

if __name__ == "__main__":
    base_dir = Path(__file__).resolve().parent.parent
    input_folder = base_dir / "input_videos"
    output_folder = base_dir / "chinese_srt"

    for video_file in os.listdir(input_folder):
        if video_file.endswith(".mp4"):
            video_path = input_folder / video_file
            output_srt_path = output_folder / video_file.replace('.mp4', '.srt')
            generate_subtitles(str(video_path), str(output_srt_path))