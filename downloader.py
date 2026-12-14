from yt_dlp import YoutubeDL
import json
import os

with open("songs.txt", "r") as f:
    urls = f.read().splitlines()

tracks = []

options = {}
options["format"] = "bestaudio"
options["outtmpl"] = "static/music/%(id)s.%(ext)s"
options["postprocessors"] = [{"key": "FFmpegExtractAudio", "preferredcodec": "mp3"}]

yt_dl = YoutubeDL(options)

for i in urls:
    if not i:
        continue

    info = yt_dl.extract_info(i, download=False)
    song = {"title": info["title"], "duration": info["duration"], "file": f"{info['id']}.mp3"}

    path = "static/music/" + f"{info['id']}.mp3"
    if os.path.exists(path) == False:
        yt_dl.download([i])

    tracks.append(song)

with open("tracks.json", "w") as f:
    json.dump(tracks, f, indent=2)
    print("Created track list in tracks.json")
