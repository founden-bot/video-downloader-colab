# Video downloader for Google Colab

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/founden-bot/video-downloader-colab/blob/main/video_downloader.ipynb)
[![Open in Kaggle](https://kaggle.com/static/images/open-in-kaggle.svg)](https://kaggle.com/kernels/welcome?src=https://github.com/founden-bot/video-downloader-colab/blob/main/video_downloader.ipynb)

A notebook that downloads videos in Google Colab or Kaggle, into the notebook or your Google Drive: YouTube videos, Shorts,
playlists and whole channels, TikTok, Instagram Reels, Facebook, X (Twitter), Vimeo and the
[other sites yt-dlp reads](https://github.com/yt-dlp/yt-dlp/blob/master/supportedsites.md). As MP4, MP3 or M4A.

1. Open it, paste your links and run the first cell.
2. Videos YouTube refuses to Colab come with the second cell.
3. The third cell saves everything to your computer as one ZIP.

Run the first cell again after a break and it goes on where it stopped. `videos/report.csv` holds one row a link: file, title,
uploader, length, and why one failed.

## "Sign in to confirm you're not a bot" in Colab

YouTube turns most cloud machines away with this message, and Colab and Kaggle run on cloud machines. The first cell downloads what
the sites still give free. For the rest, paste a key in the second cell: those videos then come through
[Suprsonic's video download API](https://suprsonic.ai/apis/video-download?utm_source=video-downloader-colab&utm_medium=readme).

Whether one of yt-dlp's usual fixes helps on a cloud machine is [tested every Monday](https://github.com/founden-bot/yt-dlp-fixes-tested).

| | |
|---|---|
| A video its site gives to the notebook | nothing, the key is not used |
| A video through the key | 3 credits, whatever its length (up to 12 hours and 2 GB) |
| Its sound only | 2 credits |
| A video that does not arrive | nothing |

[A key](https://suprsonic.ai/get-api-key?utm_source=video-downloader-colab&utm_medium=readme) comes with 25 free credits, enough for
8 videos, and needs no card. 500 credits are $9 once and do not expire: about 166 videos. 2,500 are $29: about 833
([prices](https://suprsonic.ai/plans?utm_source=video-downloader-colab&utm_medium=readme)).

On 24 December 2026 a cloud machine got 3 of 10 test videos by itself and 10 of 10 with a key
([the run](https://github.com/founden-bot/bulk-video-downloader/actions/workflows/measure.yml)).

To keep the key for next time, save it as `SUPRSONIC_API_KEY` in the notebook's secrets: the key icon on the left in Colab, **Add-ons >
Secrets** in Kaggle. In Kaggle, also turn on **Internet** in the notebook's settings.

## In your own notebook

```python
%pip install -q bulk-video-downloader

from bulk_video_downloader import download

links = ["https://www.youtube.com/watch?v=jNQXAC9IVRw", "https://www.youtube.com/shorts/k5Z7sFwFF7Q"]

for video in download(links, out="videos", format="mp3"):
    print(video.status, video.file or video.error)
```

With a key in the environment variable `SUPRSONIC_API_KEY`, the refused ones come too. The sound of each video is then a file Whisper or
any other model reads. For a dataset, `download` takes thousands of links, and
[bulk-video-downloader](https://github.com/founden-bot/bulk-video-downloader) has every option.

## Good to know

- Private and members-only videos, and live streams that are still running, are not delivered.
- Your own computer at home is often let through by YouTube: `pip install bulk-video-downloader` does the same there, usually free.
- In a GitHub workflow: [download-video-action](https://github.com/founden-bot/download-video-action). For your own app or a no-code
  tool: [video-download-api](https://github.com/founden-bot/video-download-api).
- Download only what you have the right to. The sites' own terms apply to you.
- Built on [yt-dlp](https://github.com/yt-dlp/yt-dlp), and not affiliated with it, with Google, Kaggle or the sites. Made by
  [Suprsonic](https://suprsonic.ai/?utm_source=video-downloader-colab&utm_medium=readme); questions to support@suprsonic.ai or the
  [issues](https://github.com/founden-bot/video-downloader-colab/issues).

MIT license.
