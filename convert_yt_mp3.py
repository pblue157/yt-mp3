import os
from yt_dlp import YoutubeDL

# ------------------------
# CONFIGURATION (edit these)
# ------------------------
LINKS_FILE = r"C:\main\yt-mp3\youtube_links.txt"          # text file with one YouTube link per line
OUTPUT_FOLDER = r"C:\main\yt-mp3\output"  # destination folder for MP3 files
# ------------------------

def load_links(path):
    with open(path, "r", encoding="utf-8") as f:
        links = [line.strip() for line in f if line.strip()]
    return links

def download_mp3(url, output_dir):
    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": os.path.join(output_dir, "%(title)s.%(ext)s"),
        "quiet": False,
        "noplaylist": True,

        # Extract and convert to MP3
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "320",
            }
        ]
    }

    with YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

def main():
    # Create output folder if it doesn't exist
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)

    links = load_links(LINKS_FILE)

    print(f"Found {len(links)} link(s). Starting download...\n")

    for idx, link in enumerate(links, start=1):
        print(f"[{idx}/{len(links)}] Downloading: {link}")
        try:
            download_mp3(link, OUTPUT_FOLDER)
        except Exception as e:
            print(f"Failed: {link}")
            print("Error:", e)
        print("")

    print("All downloads completed!")

if __name__ == "__main__":
    main()
