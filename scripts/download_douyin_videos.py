import os
import yt_dlp
from pathlib import Path

def download_video(url, output_folder):
    ydl_opts = {
        'format': 'bestvideo+bestaudio/best',
        'outtmpl': f'{output_folder}/%(title)s.%(ext)s',
        'merge_output_format': 'mp4',
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

def main():
    base_dir = Path(__file__).resolve().parent.parent
    output_folder = base_dir / "input_videos"
    urls_file = base_dir / "urls.txt"

    if not output_folder.exists():
        output_folder.mkdir(parents=True)

    if not urls_file.exists():
        print(f"URLs file not found: {urls_file}")
        return

    with open(urls_file, 'r') as file:
        urls = [line.strip() for line in file if line.strip()]

    for url in urls:
        try:
            print(f"Downloading video from {url}...")
            download_video(url, output_folder)
            print(f"Downloaded video from {url} successfully.")
        except Exception as e:
            print(f"Failed to download video from {url}: {e}")

if __name__ == "__main__":
    main()