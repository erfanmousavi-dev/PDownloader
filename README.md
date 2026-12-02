# PDownloader

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Textual](https://img.shields.io/badge/UI-Textual-5A5FD8)](https://textual.textualize.io/)
[![yt-dlp](https://img.shields.io/badge/downloader-yt--dlp-red)](https://github.com/yt-dlp/yt-dlp)
[![License](https://img.shields.io/badge/license-MIT-yellow.svg)](LICENSE)

PDownloader is a clean terminal downloader for video and audio, built with
[yt-dlp](https://github.com/yt-dlp/yt-dlp) and [Textual](https://textual.textualize.io/).
Paste links, press a key, and watch the downloads progress without leaving the terminal.

> **AI disclosure:** This project was created with the help of AI tools. I review,
> test, and maintain the code myself. If you find a mistake or a piece of code that
> could be simpler, please open an issue — polite feedback is always welcome.

---

## Contents

- [Features](#features)
- [Requirements](#requirements)
- [Installation](#installation)
- [Usage](#usage)
- [Keyboard shortcuts](#keyboard-shortcuts)
- [Settings](#settings)
- [Where files are saved](#where-files-are-saved)
- [Supported websites](#supported-websites)
- [Troubleshooting](#troubleshooting)
- [Project structure](#project-structure)
- [Contributing](#contributing)
- [AI assistance](#ai-assistance)
- [License](#license)

---

## Features

- Download video and audio from YouTube, SoundCloud, and many other sites supported by yt-dlp.
- Single terminal screen for links, progress, options, and logs.
- Add several links at once (separated by spaces or commas).
- Live progress with percentage, speed, and ETA.
- Choose the download quality.
- Custom download folder.
- HTTP and SOCKS5 proxy support.
- Use cookies from your browser when a site requires a signed-in session.
- Optional certificate verification bypass for trusted networks.
- Logs you can read and save for debugging.
- Mouse and keyboard friendly.

---

## Requirements

- **Python 3.10 or newer** when running from source.
- **FFmpeg** is recommended. yt-dlp needs it to merge separate video and audio
  streams, which is what the **High** quality setting uses.

Install FFmpeg with your package manager:

```bash
# macOS (Homebrew)
brew install ffmpeg

# Debian / Ubuntu
sudo apt install ffmpeg

# Windows (winget)
winget install Gyan.FFmpeg
```

---

## Installation

There are two ways to use PDownloader:

### Pre-built executable

Download the archive for your operating system from the
[Releases page](https://github.com/erfanmousavi-dev/PDownloader/releases) and run it.

> **A note about antivirus warnings:** the executable is not code-signed, so your
> system may warn that it is unsafe. If you downloaded it from the official Releases
> page, you can choose **Run Anyway** (or the equivalent option on your system).

### From source

```bash
git clone https://github.com/erfanmousavi-dev/PDownloader.git
cd PDownloader
python -m venv venv
```

Activate the virtual environment:

```bash
# Linux / macOS
source venv/bin/activate
```

```powershell
# Windows (PowerShell)
venv\Scripts\Activate.ps1
```

Install the dependencies and start the app:

```bash
pip install -r requirements.txt
python main.py
```

---

## Usage

Everything happens on one screen:

1. Paste one or more links into the input and press **Enter**.
2. Press **Ctrl+S** (or click **Download**) to download the queue.
3. Watch the progress bars. Open **Options** with **Ctrl+O** and **Logs** with
   **Ctrl+L** at any time.

Links can be separated by spaces or commas. Duplicate links are ignored.

---

## Keyboard shortcuts

| Key | Action |
| --- | --- |
| **Enter** | Add the pasted link(s) to the queue |
| **Ctrl+S** | Download every link in the queue |
| **Ctrl+R** | Remove the selected link |
| **Ctrl+O** | Open Options |
| **Ctrl+L** | Open Logs |
| **Ctrl+Q** | Quit |

All buttons also work with the mouse.

---

## Settings

Open **Options** (**Ctrl+O**) to change:

| Setting | Description |
| --- | --- |
| **Save folder** | Where downloaded files are stored. |
| **Quality** | Low, Medium (up to 720p), or High (best available). |
| **Use a proxy** | Send traffic through an HTTP or SOCKS5 proxy. |
| **Type** | Proxy protocol: HTTP or SOCKS5. |
| **Host / Port** | Proxy server address. |
| **Trust all certificates** | Skip certificate checks. Only use this on networks you trust. |
| **Use cookies from my browser** | Read cookies from your browser for sites that need a login. |
| **Browser** | Which browser to read cookies from (Firefox or Chrome). |

Settings are stored in `settings.json` next to the application.

---

## Where files are saved

| What | Location |
| --- | --- |
| Downloads | The folder chosen in Options, or `downloads/` next to the app by default. |
| Settings | `settings.json` next to the app. |
| Saved logs | `logs/` next to the app, when you click **Save to file** in the Logs dialog. |

---

## Supported websites

PDownloader uses yt-dlp, so it supports a very large number of websites. The ones I
have tested are:

- YouTube
- SoundCloud
- Other sites supported by yt-dlp

If a site does not work, open an issue with:

- The website URL.
- The error message from the Logs dialog.
- Your operating system.

---

## Troubleshooting

**A download fails, or the quality is low.**
Install FFmpeg (see [Requirements](#requirements)) and try again. Without FFmpeg,
yt-dlp cannot merge separate video and audio streams.

**YouTube asks me to sign in, or reports a bot check.**
Open **Options** and enable **Use cookies from my browser**. Choose the browser you
use for YouTube. On Windows, close the browser first so its cookie database is not
locked.

**The proxy does not work.**
Check the host and port, and make sure the proxy type is correct (HTTP or SOCKS5).

**I need more details about a failure.**
Open **Logs** with **Ctrl+L**, then click **Save to file** and include the log file
in your issue.

**My antivirus flags the executable.**
The release binary is not code-signed. Build from source if you prefer, or only use
releases from this repository.

---

## Project structure

```
PDownloader/
├── main.py                 # entry point
├── requirements.txt
└── src/
    ├── paths.py            # where settings, downloads, and logs live
    ├── models/
    │   ├── settings.py     # settings dataclass and JSON persistence
    │   └── download.py     # state of one download
    ├── services/
    │   ├── downloader.py   # yt-dlp options and download loop
    │   └── progress.py     # downloads and log storage
    └── ui/
        ├── app.py          # Textual app
        ├── styles.py       # application CSS
        ├── screens/        # main screen, options, and logs dialogs
        └── widgets/        # download progress widget
```

Downloads run in a background thread. The downloader writes progress and log lines
into `ProgressManager`, and the UI reads them on a timer. There are no callbacks
between the worker and the interface, which keeps the flow easy to follow.

---

## Contributing

Contributions, bug reports, and suggestions are welcome. If you find a problem,
open an issue or submit a pull request with a short description and, when useful,
the relevant logs.

If you find PDownloader useful, consider giving the repository a star.

---

## AI assistance

This project was built with help from AI tools, mainly for coding assistance,
documentation, and cleanup. The code is reviewed and tested by me, and I remain
responsible for it. If something looks wrong or unnecessarily complex, please
open an issue instead of assuming it is intentional.

---

## License

MIT License. See [LICENSE](LICENSE) for details.
