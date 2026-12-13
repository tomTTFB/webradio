from yt_dlp import YoutubeDL
import json

urls = ["https://www.youtube.com/watch?v=jJ4jtxiIPVI", "https://www.youtube.com/watch?v=2clzrL_gt1k"]
tracks = []

options = {}
options["format"] = "bestaudio"
options["outtmpl"] = "static/music/%(id)s.%(ext)s"
options["postprocessors"] = [{"key": "FFmpegExtractAudio", "preferredcodec": "mp3"}]

yt_dl = YoutubeDL(options)

for i in urls:
    info = yt_dl.extract_info(i, download=True)
    song = {"title": info["title"], "duration": info["duration"], "file": f"{info['id']}.mp3"}

    tracks.append(song)

with open("tracks.json", "w") as f:
    json.dump(tracks, f, indent=2)
    print("Created track list in tracks.json")
