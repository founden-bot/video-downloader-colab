"""Writes video_downloader.ipynb from the cells below: python tests/build.py"""

import json
import os

REPOSITORY = "founden-bot/video-downloader-colab"
VERSION = "1.0.1"

INTRO = f"""# Video downloader

Downloads videos from YouTube, YouTube Shorts, TikTok, Instagram, Facebook, X and the
[other sites yt-dlp reads](https://github.com/yt-dlp/yt-dlp/blob/master/supportedsites.md), as MP4, MP3 or M4A, into this notebook
or your Google Drive. A playlist or a channel gives all its videos.

1. Fill in the first cell and run it.
2. Did YouTube say **"Sign in to confirm you're not a bot"**? It turns most of Google Colab's machines away. The second cell gets
   those videos with a key, which comes with 25 free credits.
3. The third cell saves everything to your own computer.

Download only what you have the right to. [How it works, and its prices](https://github.com/{REPOSITORY})."""

DOWNLOAD = f'''#@title 1. Download {{ display-mode: "form" }}
#@markdown One link, or several with a space between them:
links = "https://www.youtube.com/watch?v=jNQXAC9IVRw"  #@param {{type:"string"}}
#@markdown Or a file with links in it (text, CSV or JSON) that you put in the folder on the left:
file_with_links = ""  #@param {{type:"string"}}
format = "mp4"  #@param ["mp4", "mp3", "m4a"]
quality = "1080"  #@param ["360", "480", "720", "1080", "best"]
#@markdown Of each playlist or channel, at most this many videos, the newest first:
most_videos = 50  #@param {{type:"integer"}}
save_to = "This notebook"  #@param ["This notebook", "Google Drive"]

import os, subprocess, sys
subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--upgrade", "bulk-video-downloader>=0.1.7,<0.2"], check=True)
from bulk_video_downloader import cli

if os.path.isdir("/kaggle/working"):
    folder = "/kaggle/working/videos"
elif save_to == "Google Drive":
    from google.colab import drive
    drive.mount("/content/drive")
    folder = "/content/drive/MyDrive/videos"
else:
    folder = os.path.abspath("videos")


def saved_key():
    """SUPRSONIC_API_KEY from the notebook's own secrets, when it is kept there."""
    try:
        from google.colab import userdata
        return userdata.get("SUPRSONIC_API_KEY")
    except Exception:
        pass
    try:
        from kaggle_secrets import UserSecretsClient
        return UserSecretsClient().get_secret("SUPRSONIC_API_KEY")
    except Exception:
        return ""


def download():
    """Whether some of them are still missing."""
    wanted = [text for text in (links.strip(), file_with_links.strip()) if text]
    return cli.main([*wanted, "-o", folder, "-f", format, "-q", quality, "-n", str(most_videos)],
                    via="video-downloader-colab/{VERSION}",
                    with_key="Then run the next cell and paste the key. It goes on with these.")


if not os.environ.get("SUPRSONIC_API_KEY"):
    os.environ["SUPRSONIC_API_KEY"] = saved_key() or ""
missing = False
if links.strip() or file_with_links.strip():
    missing = download()
else:
    print("Put a link in the first field, then run this cell again.")'''

KEY = '''#@title 2. The videos YouTube refused: paste a key { display-mode: "form" }
#@markdown [Get a key](https://suprsonic.ai/get-api-key?utm_source=video-downloader-colab&utm_medium=notebook): 25 free credits, no
#@markdown card. A video is 3 credits, its sound 2, and one that does not arrive costs nothing. The key stays in this session. To
#@markdown keep it, save it as `SUPRSONIC_API_KEY` in the notebook's secrets.

from getpass import getpass
if not missing:
    print("Nothing is missing, so no key is needed.")
elif key := getpass("Key (or only Enter, to go on without one): ").strip():
    os.environ["SUPRSONIC_API_KEY"] = key
    missing = download()'''

SAVE = '''#@title 3. Save to your computer { display-mode: "form" }
import shutil
packed = shutil.make_archive("videos", "zip", folder)
try:
    from google.colab import files
    files.download(packed)
except ImportError:
    print("Packed in", packed)'''


def cell(kind: str, name: str, text: str) -> dict:
    lines = text.splitlines(keepends=True)
    extra = {"execution_count": None, "outputs": []} if kind == "code" else {}
    return {"cell_type": kind, "id": name, "metadata": {"cellView": "form"} if kind == "code" else {}, "source": lines, **extra}


NOTEBOOK = {
    "cells": [cell("markdown", "intro", INTRO), cell("code", "download", DOWNLOAD), cell("code", "key", KEY), cell("code", "save", SAVE)],
    "metadata": {
        "colab": {"name": "video_downloader.ipynb", "provenance": []},
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python"},
    },
    "nbformat": 4,
    "nbformat_minor": 5,
}

if __name__ == "__main__":
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "video_downloader.ipynb")
    with open(path, "w", encoding="utf-8") as file:
        json.dump(NOTEBOOK, file, indent=1, ensure_ascii=False)
        file.write("\n")
