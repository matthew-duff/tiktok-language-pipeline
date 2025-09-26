""" import whisper

model = whisper.load_model("turbo", weights_only=True)
result = model.transcribe("./TikTok/juddy_dj/vid.mp3")
print(result["text"])
 """

import sys
import os
import argparse

import whisper_timestamped as whisper

import datetime
from googletrans import Translator
import asyncio

from captions import process_video

import subprocess
import time


def transcribe_audio(audio_file):
    audio = whisper.load_audio(audio_file)

    model = whisper.load_model("turbo")

    return whisper.transcribe(model, audio, language="en")


# Function to format timestamp
def format_time(seconds):
    ms = int((seconds - int(seconds)) * 1000)
    t = datetime.timedelta(seconds=int(seconds))
    return f"{str(t)}.{ms:03}".replace(".", ",")


async def translate_text(text: str):
    async with Translator() as translator:
        return await translator.translate(text, dest="zh-cn")


def write_srt(data):

    with open("captions.srt", "w") as captions:
        for index, section in enumerate(data["segments"]):
            # Index
            captions.write(str(index + 1))
            captions.write("\n")
            # Start
            start = format_time(section["start"])
            captions.write(start)
            captions.write(" --> ")
            # End
            if index + 1 < len(data["segments"]):
                end = format_time(data["segments"][index + 1]["start"])
            else:
                end = format_time(section["end"])
            captions.write(end)
            captions.write("\n")
            # Text

            translation = asyncio.run(translate_text(section["text"]))
            for i in range(0, len(translation.text), 10):
                captions.write(translation.text[i : i + 10])
                captions.write("\\N")
            captions.write("\n")
            captions.write("\n")


def download_vids(LinksPath):
    # Download videos

    with open("resources/downloaded.txt", "r") as f:
        downloaded = set(f.readlines())

    with open(LinksPath, "r") as f:
        links = f.readlines()
        for link in links:
            if link in downloaded:
                continue

            command = [
                "yt-dlp",
                "-o",
                "TikTok/%(uploader)s/%(title).20s - %(id)s.%(ext)s",
                link,
            ]

            subprocess.run(command, check=True)

            with open("resources/downloaded.txt", "a") as f:
                f.write(link)

            time.sleep(5)


def create_audio(input_video, output_audio):
    # Extract audio from video

    command = [
        "ffmpeg",
        "-i",
        input_video,
        output_audio,
    ]

    subprocess.run(command, check=True)


def add_music(input_video):
    # Add music to video

    cleaned_path = output.replace(" ", "_").replace("#", "")
    if cleaned_path != output:
        os.rename(output, cleaned_path)

    command = [
        "ffmpeg",
        "-i",
        cleaned_path,  # Input video file
        "-i",
        "resources/music.mp3",  # Input background music
        "-filter_complex",
        "[0:a][1:a]amix=inputs=2:duration=shortest:dropout_transition=3,volume=2.0[a]",  # Mix and adjust volume
        "-map",
        "0:v:0",  # Map video from the first input
        "-map",
        "[a]",  # Map the mixed audio
        "-c:v",
        "copy",  # Copy the video stream without re-encoding
        "-c:a",
        "aac",  # Encode the mixed audio stream to AAC
        "-shortest",  # Ensure the output duration matches the shorter stream
        cleaned_path.replace(".mp4", "_with_music.mp4"),  # Output file path
    ]
    subprocess.run(command, check=True)

    print(f"Added music to {input_video}")


def process_link(creator, video):
    input_video = f"./TikTok/{creator}/{video}.mp4"
    input_audio = f"./TikTok/{creator}/{video}.mp3"

    # Check the file doesn't already exist
    if os.path.exists(input_audio):
        print(f"Skipping {input_audio}")
        return

    create_audio(input_video, input_audio)

    transcription = transcribe_audio(input_audio)
    write_srt(transcription)
    # add_new_subtitle("input.mp4

    os.makedirs(f"./output/{creator}", exist_ok=True)
    output_video = f"./output/{creator}/{video}.mp4"

    file_extension = os.path.splitext(input_video)[1].lower()

    if file_extension != ".mp4":
        print("Only MP4 files are supported without batch processing.")
        sys.exit(1)

    process_video(input_video, "captions.srt", output_video)

    return output_video


def parse_arguments():
    parser = argparse.ArgumentParser(description="TikTok Video Processing Application")
    parser.add_argument(
        "-i", "--input", 
        default="personalfinance.txt",
        help="Path to file containing TikTok URLs (default: personalfinance.txt)"
    )
    parser.add_argument(
        "--skip-download", 
        action="store_true",
        help="Skip downloading videos and only process existing ones"
    )
    parser.add_argument(
        "--skip-music", 
        action="store_true",
        help="Skip adding background music to processed videos"
    )
    parser.add_argument(
        "--creator", 
        help="Process videos from a specific creator only"
    )
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_arguments()
    
    # Validate input file exists
    if not os.path.exists(args.input):
        print(f"Error: Input file '{args.input}' not found.")
        print("Please provide a valid file containing TikTok URLs.")
        sys.exit(1)
    
    # Download vids (unless skipped)
    if not args.skip_download:
        print(f"Downloading videos from: {args.input}")
        download_vids(args.input)
    else:
        print("Skipping video download...")

    # Process videos
    tiktok_dir = "./TikTok"
    if not os.path.exists(tiktok_dir):
        print(f"Error: TikTok directory '{tiktok_dir}' not found.")
        print("Please download videos first or check your directory structure.")
        sys.exit(1)
    
    creators_to_process = [args.creator] if args.creator else os.listdir(tiktok_dir)
    
    for creator in creators_to_process:
        creator_path = os.path.join(tiktok_dir, creator)
        if not os.path.isdir(creator_path):
            continue
            
        print(f"Processing videos for creator: {creator}")
        for video in os.listdir(creator_path):
            if video.endswith(".mp4"):
                output = process_link(creator, video[:-4])
                if not output:
                    continue
                if not args.skip_music:
                    add_music(output)
                else:
                    print(f"Skipping music addition for: {output}")
