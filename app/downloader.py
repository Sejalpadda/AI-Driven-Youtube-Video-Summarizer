import yt_dlp
import tempfile
import os

def download_audio(video_url):
    """Downloads YouTube video audio as MP3 and returns file path."""
    temp_dir = tempfile.mkdtemp()
    outtmpl = os.path.join(temp_dir, "audio.%(ext)s")
    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": outtmpl,
        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "192",
        }],
        "quiet": True,
        "no_warnings": True
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([video_url])

    for f in os.listdir(temp_dir):
        if f.endswith(".mp3"):
            return os.path.join(temp_dir, f)
    raise FileNotFoundError("MP3 file not found after download.")
