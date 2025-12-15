#!/bin/bash

# Activate the virtual environment
source .venv/bin/activate

# Step 1: Generate Chinese subtitles for all videos
python scripts/generate_chinese_srt.py

# Step 2: Translate all Chinese subtitles to Japanese
python scripts/translate_srt.py

echo "Batch processing completed: All videos processed for subtitles and translations."