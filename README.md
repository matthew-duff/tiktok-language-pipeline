# TikTok Video Processing Application

This application automates the process of downloading TikTok videos, transcribing their audio content, translating it to Chinese, adding subtitles, and enhancing the videos with background music.

## Background & Purpose

This tool was created in response to the pending TikTok ban in the United States, as content creators and businesses were seeking alternative platforms to maintain their audience reach. **Xiaohongshu (Red Note)** emerged as a primary destination for English-speaking creators looking to expand into the Chinese market.

This application formed part of a broader commercial strategy to assist TikTok creators in migrating their existing content to Xiaohongshu by:

- **Automated Chinese Dubbing**: Converting English audio to Chinese through AI transcription and translation
- **Localized Subtitles**: Adding Chinese subtitles to make content accessible to Chinese audiences
- **Content Adaptation**: Preparing existing TikTok content for the Chinese social media landscape
- **Creator Migration Support**: Enabling seamless transition of content libraries to new platforms

The tool specifically targets **personal finance and financial literacy content**, recognizing the high demand for such educational material in the Chinese market and the opportunity for English-speaking financial educators to reach new audiences.

## Overview

The application consists of two main modules:

- **`main.py`**: Core processing pipeline that handles video downloading, audio transcription, translation, and music addition
- **`captions.py`**: Subtitle processing utilities for converting SRT files to ASS format and embedding subtitles into videos

## Features

### 🎥 Content Migration Pipeline
1. **Bulk Video Download**: Automatically downloads entire creator libraries from TikTok URLs using `yt-dlp`
2. **Audio Processing**: Extracts and processes audio from downloaded videos using FFmpeg
3. **AI Transcription**: Transcribes English audio using OpenAI's Whisper model with precise timestamps
4. **Chinese Translation**: Translates transcribed text from English to Chinese using Google Translate
5. **Localized Subtitles**: Creates SRT subtitle files with Chinese translations optimized for Chinese audiences
6. **Professional Embedding**: Converts SRT to ASS format and embeds subtitles with Chinese-friendly styling
7. **Content Enhancement**: Adds background music to create polished, platform-ready content

### 🌏 Xiaohongshu Optimization
- **Chinese Market Focus**: Specifically designed for content adaptation to Chinese social media standards
- **Financial Content Specialization**: Optimized for personal finance and investment education content
- **Creator-Friendly**: Enables content creators to maintain their brand while reaching new markets
- **Scalable Processing**: Handles large volumes of content for commercial creator migration projects

### 📁 File Organization
- Downloads videos to `TikTok/{creator}/{video_title}.mp4`
- Processes videos and saves output to `output/{creator}/{video_title}.mp4`
- Tracks downloaded URLs in `resources/downloaded.txt` to avoid re-downloading

## Requirements

### Python Dependencies
Install all required Python packages:
```bash
pip install -r requirements.txt
```

Or install individually:
```bash
pip install whisper-timestamped googletrans moviepy
```

### External Tools
- **yt-dlp**: For downloading TikTok videos
  ```bash
  pip install yt-dlp
  ```
- **FFmpeg**: For video/audio processing
  - **macOS**: `brew install ffmpeg`
  - **Ubuntu/Debian**: `sudo apt install ffmpeg`
  - **Windows**: Download from [ffmpeg.org](https://ffmpeg.org/download.html)
- **OpenAI Whisper**: For speech recognition (automatically downloaded with whisper-timestamped)

### File Structure
```
tiktok/
├── main.py                 # Main processing script
├── captions.py            # Subtitle processing utilities
├── personalfinance.txt    # List of TikTok URLs to process
├── TikTokLinks.txt        # Alternative URL list
├── resources/
│   ├── downloaded.txt    # Tracks downloaded URLs
│   ├── music.mp3         # Background music file
│   └── fonts/            # Font files for subtitles
├── TikTok/               # Downloaded videos (organized by creator)
└── output/              # Processed videos with subtitles
```

## Usage

### Basic Usage
```bash
python main.py
```

The script will:
1. Read TikTok URLs from `personalfinance.txt` (default)
2. Download videos (skipping already downloaded ones)
3. Process each video through the complete pipeline
4. Save final videos with Chinese subtitles and background music

### Command-Line Options
```bash
python main.py [OPTIONS]
```

**Available Options:**
- `-i, --input PATH`: Specify input file containing TikTok URLs (default: `personalfinance.txt`)
- `--skip-download`: Skip downloading videos and only process existing ones
- `--skip-music`: Skip adding background music to processed videos
- `--creator CREATOR_NAME`: Process videos from a specific creator only
- `-h, --help`: Show help message

### Usage Examples
```bash
# Use default input file
python main.py

# Use custom input file
python main.py -i TikTokLinks.txt

# Process only existing videos (skip download)
python main.py --skip-download

# Process videos without adding music
python main.py --skip-music

# Process videos from a specific creator
python main.py --creator "chriskjchoi"

# Combine options
python main.py -i custom_urls.txt --creator "tashinvests" --skip-music
```

### Individual Video Processing
```bash
python captions.py input_video.mp4 -s subtitles.srt -o output_video.mp4
```

### Batch Processing
```bash
python captions.py /path/to/video/directory --batch
```

## Configuration

### Video Sources
Edit `personalfinance.txt` or `TikTokLinks.txt` to add TikTok URLs:
```
https://www.tiktok.com/@creator/video/1234567890
https://www.tiktok.com/@anothercreator/video/0987654321
```

### Background Music
Place your background music file at `resources/music.mp3`. The application will mix this with the original video audio.

### Subtitle Styling
The application uses predefined subtitle styles optimized for TikTok videos:
- Font: PingFang (Chinese-friendly)
- Size: 80px
- Color: White text with black outline
- Position: Bottom center

## Processing Details

### Audio Transcription
- Uses OpenAI Whisper "turbo" model for fast, accurate transcription
- Generates timestamps for each speech segment
- Processes audio in English language

### Translation
- Translates transcribed text to Simplified Chinese (zh-cn)
- Uses Google Translate API
- Handles text formatting for subtitle display

### Video Enhancement
- Embeds Chinese subtitles using ASS format
- Adds background music with volume mixing
- Maintains original video quality (no re-encoding)
- Outputs videos optimized for TikTok format

## Output

Processed videos are saved with the naming convention:
```
output/{creator}/{video_title}.mp4
output/{creator}/{video_title}_with_music.mp4
```

## Error Handling

- Skips already downloaded videos
- Handles missing audio files gracefully
- Provides detailed error messages for FFmpeg operations
- Cleans up temporary files automatically

## Commercial Use Case

### Target Users
- **TikTok Creators**: Financial educators, investment advisors, and personal finance influencers
- **Content Agencies**: Marketing agencies helping creators expand to Chinese markets
- **Business Migration Services**: Companies specializing in platform migration and localization

### Business Value
- **Market Expansion**: Enables English-speaking creators to tap into the massive Chinese market
- **Content Preservation**: Protects creator investments in existing content libraries
- **Competitive Advantage**: Provides first-mover advantage in Xiaohongshu's growing financial content space
- **Revenue Diversification**: Creates new revenue streams through Chinese audience engagement

## Notes

- The application is specifically designed for personal finance content migration to Chinese markets
- Videos are processed sequentially to avoid overwhelming the system
- Includes a 5-second delay between downloads to be respectful to TikTok's servers
- Supports both individual video processing and batch operations for commercial-scale migration

## Troubleshooting

### Common Issues
1. **FFmpeg not found**: Install FFmpeg and ensure it's in your PATH
2. **yt-dlp not found**: Install yt-dlp: `pip install yt-dlp`
3. **Whisper model download**: First run may take time to download the Whisper model
4. **Translation errors**: Check internet connection for Google Translate API

### File Permissions
Ensure the application has write permissions to:
- `TikTok/` directory (for downloads)
- `output/` directory (for processed videos)
- `resources/downloaded.txt` (for tracking)
