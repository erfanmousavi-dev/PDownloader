## About This Project

PDownloader is a terminal-based video and audio downloader that uses **yt-dlp** for downloading and **Textual** for the user interface.

I used **AI** tools during development to help with repetitive coding tasks, documentation cleanup, and translation. AI is a tool, and I still review, test, and maintain the code myself.

If you notice any mistakes, bad practices, or unnecessary AI-generated code, please let me know politely by opening an issue. Suggestions and improvements are welcome!

---

# Screenshots

<p align="center">
  <img src="screenshots/1.png" width="48%" alt="Main screen with the link queue and download progress">
  <img src="screenshots/3.png" width="48%" alt="Options">
</p>

<p align="center">
  <img src="screenshots/2.png" width="48%" alt="Logs">
</p>

---

# Installation

There are two ways to use **PDownloader**:

1. **Download the source code** and run it with Python.
2. **Download a pre-built executable** from the GitHub Releases page for your operating system.

# Notice

If you use the pre-built executable, your operating system or antivirus may warn that it could be unsafe. This is because the application is not digitally signed by a certified developer. If you downloaded it from the official GitHub Releases page, you can safely choose **Run Anyway** (or the equivalent option on your operating system).

If you prefer to run the application from source, follow these steps:

```bash
git clone https://github.com/erfanmousavi-dev/PDownloader.git
```

```bash
cd PDownloader
```

```bash
python -m venv venv
```

### Linux / macOS

```bash
source venv/bin/activate
```

### Windows (PowerShell)

```powershell
venv\Scripts\Activate.ps1
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python main.py
```

---

# Usage

Everything happens on one screen:

1. Paste one or more links into the input and press **Enter**.
2. Press **Ctrl+S** (or click **Download**) to start downloading the queue.
3. Watch the progress bars. Use **Ctrl+O** for settings and **Ctrl+L** for logs at any time.

| Key | Action |
| --- | --- |
| **Enter** | Add the pasted link(s) to the queue |
| **Ctrl+S** | Download every link in the queue |
| **Ctrl+R** | Remove the selected link |
| **Ctrl+O** | Open options |
| **Ctrl+L** | Open logs |
| **Ctrl+Q** | Quit |

Links can be separated by spaces or commas, and duplicate links are ignored.
All buttons also work with the mouse.

---

# Features

* Video and audio downloads using yt-dlp
* Terminal user interface using Textual
* Single screen for links, progress, options and logs
* Multiple download links
* Custom download location
* Download quality selection
* Proxy support
* Browser cookie support
* Live download progress with speed and ETA
* Application logs for debugging

---

# Supported Websites

PDownloader uses **yt-dlp**, so it supports many websites.

I have tested:

* YouTube
* SoundCloud
* Other websites supported by yt-dlp

If a website does not work, please open an issue with:

* Website URL
* Error message from the logs
* Your operating system

and I will try to investigate the problem.

---

# Settings

Open **Options** (**Ctrl+O**) to change:

* Download folder
* Download quality
* Proxy settings
* Certificate verification
* Browser cookie settings

Settings are stored in `settings.json` next to the application.

---

# How the Code Is Organized

The code is split into small pieces:

```
src/
  models/     plain data: settings and the state of one download
  services/   yt-dlp wrapper, progress and log storage
  ui/         Textual screens, widgets and styles
  paths.py    where settings, downloads and logs are kept
```

Downloading happens in a background thread. The downloader writes progress and log
lines into `ProgressManager`; the UI reads them a few times per second and updates
the widgets. There are no callbacks between the worker and the interface, which
keeps the flow easy to follow.

---

# Contributing

Contributions, bug reports, and suggestions are welcome.

If you find a problem, please open an issue or submit a pull request.

---

# License

This project is open source. Check the repository license for more information.
