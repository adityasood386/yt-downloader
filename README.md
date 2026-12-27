<div align="center">

# 🎬 YT Downloader

### Grab the full video, or just the audio. 🎧

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![yt-dlp](https://img.shields.io/badge/yt--dlp-powered-FF0000?style=for-the-badge&logo=youtube&logoColor=white)
![FFmpeg](https://img.shields.io/badge/FFmpeg-required-007808?style=for-the-badge&logo=ffmpeg&logoColor=white)

A lightweight Python tool for downloading YouTube videos and audio, built on **yt-dlp** and **FFmpeg**.

[Features](#-features) • [Installation](#-installation) • [Usage](#-usage) • [Troubleshooting](#-troubleshooting)

</div>

---

## ✨ Features

- 📹 **Video + audio** merged into a single `.mkv` file
- 🎚️ **Quality picker** that lists the resolutions available for your video
- 🌈 **HDR support**, listed separately from SDR
- 🎵 **Audio-only mode** that saves a 192 kbps MP3
- ⚡ **Faster downloads** with 4 concurrent fragments

## 🧠 How It Works

```mermaid
flowchart LR
    A[🔗 Paste URL] --> B{Mode?}
    B -->|1. Video + Audio| C[Pick quality / HDR]
    C --> D[FFmpeg merges to MKV]
    B -->|2. Audio Only| E[FFmpeg converts to MP3]
    D --> F[📁 Saved file]
    E --> F
```

## 📦 Installation

**Prerequisites:** Python 3.10+, FFmpeg and [Node.js](https://nodejs.org/) 22+ (used by yt-dlp for YouTube).

| OS | Install FFmpeg |
|----|----------------|
| Windows | `winget install ffmpeg` |
| macOS | `brew install ffmpeg` |
| Ubuntu / Debian | `sudo apt install ffmpeg` |

```bash
git clone https://github.com/adityasood386/yt-downloader.git
cd yt-downloader
pip install -U "yt-dlp[default]"
```

## 🚀 Usage

```bash
python main.py
```

Example session:

```text
YouTube URL: https://www.youtube.com/watch?v=VIDEO_ID

Select download mode:
1. Video + Audio
2. Audio Only

Enter choice (1 or 2): 1

Available qualities:
1. 2160p (HDR)
2. 2160p
3. 1080p

Select quality (number): 3
```

Files are saved in the folder you run the script from.

> 💡 To get `m4a` or `opus` instead of MP3, change `preferredcodec` in `main.py`.

## 📂 Project Structure

```
yt-downloader/
├── main.py        # Entry point
└── README.md
```

## 🛠 Troubleshooting

| Problem | Fix |
|---------|-----|
| `ffmpeg not found` | Install FFmpeg, add it to PATH, then restart the terminal |
| Download fails or `HTTP Error 403` | Update with `pip install -U "yt-dlp[default]"` |
| JavaScript runtime warning or missing qualities | Check `node --version` shows 22 or newer |
| `No module named yt_dlp` | Run `pip install "yt-dlp[default]"` in the same environment as the script |

## 🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first.

## ⚠️ Disclaimer

This project is for educational and personal use. Download only content you own or have permission to download, and follow YouTube's Terms of Service.

---

<div align="center">

Made with ❤️ by [Aditya](https://github.com/adityasood386)

⭐ Star this repo if you found it useful!

</div>