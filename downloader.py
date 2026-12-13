from yt_dlp import YoutubeDL

urls = ["https://www.youtube.com/watch?v=jJ4jtxiIPVI", "https://www.youtube.com/watch?v=2clzrL_gt1k"]

options = {}
options["format"] = "bestaudio"
options["outtmpl"] = "static/music/%(id)s.%(ext)s"
options["postprocessors"] = [{"key": "FFmpegExtractAudio", "preferredcodec": "mp3"}]

yt_dl = YoutubeDL(options)

for i in urls:
    info = yt_dl.extract_info(i, download=True)
