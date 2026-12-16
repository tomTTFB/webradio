# WebRadio

WebRadio is a flask music player app that syncs all listeners song and playback time.

## Demo

Listen to the demo at: <https://webradio.tomttfb.com>

Currently it only has 2 songs from Fallout 4's Diamond City Radio

## Description

The server saves its start time when it boots and uses each song's length from `tracks.json` to work out where the song would be right now. The page asks `/api/now` for the current song and offset, loads that MP3, jumps to the offset and plays and then asks again when the song ends. It also times how long the request and loading took and adds that onto the offset, so people on slower connections won't end up behind everyone else.

Songs are also easily downloaded from YouTube with a script using yt-dlp

## Features:

* Synced playback across all listeners
* Now playing display
* Volume slider
* Light and dark mode
* Downloader that skips songs you already have

### Screenshots

![WebRadio screenshot](images/webradio.png)

## Getting Started

### Dependencies

* Python 3
* **ffmpeg** is used to convert downloaded audio to MP3.
* **Deno**, which yt-dlp needs for YouTube.

### Installing

* Clone the repo and set up a virtual environment:
```
git clone https://github.com/tomTTFB/WebRadio.git
cd WebRadio
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```
* Add YouTube links to `songs.txt` (one per line)
* Download the songs. This saves them to `static/music/` and creates `tracks.json`:
```
python downloader.py
```

### Executing program

* Start the server:
```
python app.py
```
* Open http://127.0.0.1:5000 in your browser
* Press **Tune in**

## Help

* **No sound after pressing Tune in:** check `static/music/` has MP3s in it and that `tracks.json` isn't empty. If not, run `python downloader.py` again.
* **yt-dlp warning about a JavaScript runtime:** install Deno (see Dependencies).
* **Downloader errors on a blank line:** make sure `songs.txt` only has links in it.

## License

MIT
