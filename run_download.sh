#!/bin/bash

# Activate the virtual environment
source .venv/bin/activate

# Run the Douyin video downloader script
python scripts/download_douyin_videos.py < urls.txt

echo "Download process completed."