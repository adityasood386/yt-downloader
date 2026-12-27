import yt_dlp

url = input("YouTube URL: ").strip()

print("\nSelect download mode:")
print("1. Video + Audio")
print("2. Audio Only")
mode = input("\nEnter choice (1 or 2): ").strip()

base_opts = {
    "concurrent_fragment_downloads": 4,
    "extractor_args": {
        "youtube": {
            "js_runtimes": ["node"]
        }
    },
    "outtmpl": "downloads/%(title)s.%(ext)s",
}

if mode == "2":
    print("\nDownloading audio only...")
    ydl_opts = {
        **base_opts,
        "format": "bestaudio/best",
        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",  # Change to "m4a" or "opus", or remove postprocessors to keep original
            "preferredquality": "192",
        }],
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

elif mode == "1":
    # Step 1: extract info without downloading
    with yt_dlp.YoutubeDL({"quiet": True}) as ydl:
        info = ydl.extract_info(url, download=False)
        formats = info.get("formats", [])

    # Step 2: collect unique video qualities, separating SDR and HDR
    available_options = []

    for f in formats:
        height = f.get("height")
        if height and f.get("vcodec") != "none":
            dyn_range = f.get("dynamic_range", "SDR")
            is_hdr = bool(dyn_range and dyn_range != "SDR")

            option = {"height": height, "is_hdr": is_hdr}
            if option not in available_options:
                available_options.append(option)

    if not available_options:
        print("No video formats found.")
        exit()

    # Sort by height descending, then put HDR formats first if heights match
    available_options.sort(key=lambda x: (x["height"], x["is_hdr"]), reverse=True)

    print("\nAvailable qualities:")
    for i, opt in enumerate(available_options, 1):
        hdr_label = " (HDR)" if opt["is_hdr"] else ""
        print(f"{i}. {opt['height']}p{hdr_label}")

    # Step 3: ask user to choose quality
    choice = int(input("\nSelect quality (number): ")) - 1
    chosen_option = available_options[choice]
    chosen_height = chosen_option["height"]
    chosen_hdr = chosen_option["is_hdr"]

    hdr_label = " (HDR)" if chosen_hdr else ""
    print(f"\nDownloading {chosen_height}p{hdr_label} (Video + Audio)...")

    # Step 4: attach +bestaudio to every video fallback branch
    if chosen_hdr:
        format_selector = (
            f"bestvideo[height={chosen_height}][dynamic_range!=SDR]+bestaudio/"
            f"best[height={chosen_height}]"
        )
    else:
        format_selector = (
            f"bestvideo[height={chosen_height}][dynamic_range=SDR]+bestaudio/"
            f"bestvideo[height={chosen_height}]+bestaudio/"
            f"best[height={chosen_height}]"
        )

    ydl_opts = {
        **base_opts,
        "format": format_selector,
        "merge_output_format": "mkv",
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

else:
    print("Invalid choice. Please enter 1 or 2.")