#!/bin/bash

# Batch Transcribe TikTok Videos
# Usage: ./batch_transcribe.sh

# Array of TikTok URLs to transcribe
urls=(
  "https://www.tiktok.com/@example1/video/1111111111"
  "https://www.tiktok.com/@example2/video/2222222222"
  "https://www.tiktok.com/@example3/video/3333333333"
)

# Configuration
MODEL="base"           # Whisper model to use
FORMAT="txt"          # Output format (txt, srt, json)
OUTPUT_DIR="batch_output"  # Directory for output files

echo "Starting batch transcription..."
echo "Model: $MODEL"
echo "Format: $FORMAT"
echo "Output directory: $OUTPUT_DIR"
echo "Videos to process: ${#urls[@]}"
echo "---"

# Create output directory
mkdir -p "$OUTPUT_DIR"

# Counter for progress
count=0
total=${#urls[@]}

# Process each URL
for url in "${urls[@]}"; do
  count=$((count + 1))
  echo "[$count/$total] Processing: $url"

  transkript transcribe "$url" \
    --model "$MODEL" \
    --format "$FORMAT" \
    --output-dir "$OUTPUT_DIR"

  if [ $? -eq 0 ]; then
    echo "✓ Success"
  else
    echo "✗ Failed"
  fi

  echo "---"
done

echo "Batch transcription complete!"
echo "Results saved to: $OUTPUT_DIR"
