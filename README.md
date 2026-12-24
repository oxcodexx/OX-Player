 <div align="center">

<img src="https://readme-svg-typing-generator.vercel.app/api?lines=OX-PLAYER;YOUR+MUSIC+IN+THE+TERMINAL.&animation=typing&color=00E5FF&background=00000000&size=34&center=true&vCenter=true&width=850&height=100&duration=3000&pause=1200" alt="OX-Player animated title" />

**A terminal music player built for people who love music and the command line.**

<br />

<a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.12+-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" /></a>
<a href="https://www.pygame.org/"><img src="https://img.shields.io/badge/Audio-Pygame-00A86B?style=flat-square" alt="Pygame" /></a>
<a href="https://pypi.org/project/readchar/"><img src="https://img.shields.io/badge/Input-Readchar-444444?style=flat-square" alt="Readchar" /></a>
<img src="https://img.shields.io/badge/Platform-Windows%20%7C%20Linux-3A8BE2?style=flat-square" alt="Platforms" />

<br /><br />

[![Overview](https://img.shields.io/badge/◈_Overview-00E5FF?style=for-the-badge&labelColor=0B0F14)](#-about)
[![Preview](https://img.shields.io/badge/▶_Preview-7B5CFF?style=for-the-badge&labelColor=0B0F14)](#-preview)
[![Features](https://img.shields.io/badge/✦_Features-00E5FF?style=for-the-badge&labelColor=0B0F14)](#-features)
[![Controls](https://img.shields.io/badge/⌨_Keyboard-7B5CFF?style=for-the-badge&labelColor=0B0F14)](#-keyboard-shortcuts)
[![Install](https://img.shields.io/badge/⚙_Installation-00E5FF?style=for-the-badge&labelColor=0B0F14)](#-installation)
[![Structure](https://img.shields.io/badge/◇_Structure-7B5CFF?style=for-the-badge&labelColor=0B0F14)](#-project-structure)
[![Source](https://img.shields.io/badge/View_Source-111827?style=for-the-badge&logo=github&logoColor=white&labelColor=0B0F14)](https://github.com/oxcodexx/OX-Player)

</div>

<img src="https://readme-svg-wave-divider-generator.vercel.app/wave?type=sin&color_top=00D9FF&color_bottom=111827&height=90&amplitude=22&frequency=1.5&layers=2" alt="" width="100%" />

## ♪ About

OX-Player is a terminal-based music player written in Python. I wanted to play my local music without leaving the command line, so I built this around Pygame for audio playback and Readchar for keyboard input.

You can play local tracks, move through your library, pause and resume, stop playback, and adjust the volume, all from the keyboard. It's a small project with a simple goal: your music, right inside your terminal.

## ▶ Preview

<div align="center">

**OX-PLAYER — LIVE DEMO**

<a href="https://github.com/oxcodexx/OX-Player/blob/main/assets/OX-Player-Test.mp4">
<img src="https://img.shields.io/badge/▶_WATCH_OX--PLAYER_DEMO-00E5FF?style=for-the-badge&labelColor=0B0F14" alt="Watch OX-Player Demo" />
</a>

<br />

[Open the original MP4 recording](https://github.com/oxcodexx/OX-Player/blob/main/assets/OX-Player-Test.mp4)

</div>

<!--
For inline playback on GitHub:
Upload OX-Player-Test.mp4 through the GitHub README web editor.
Replace the placeholder below with the GitHub-generated user-attachments URL.
Keep the generated URL on the video src attribute.
-->

<!-- <video src="PASTE_GITHUB_VIDEO_ATTACHMENT_URL_HERE" controls></video> -->

## ✦ Features

<table>
<tr>
<td width="50%" valign="top">

### ♫ Music Playback

Play local audio files straight from the terminal.

</td>
<td width="50%" valign="top">

### ⌨ Keyboard Navigation

Move through your library with the arrow keys and play tracks with Enter.

</td>
</tr>
<tr>
<td width="50%" valign="top">

### ◉ Track Navigation

Jump to the next or previous track with a single key press.

</td>
<td width="50%" valign="top">

### ◈ Volume Control

Raise or lower playback volume with `+` and `-`.

</td>
</tr>
<tr>
<td width="50%" valign="top">

### ▣ Playback Management

Pause, resume, and stop playback from the keyboard.

</td>
<td width="50%" valign="top">

### ⚡ Python Powered

Built with Python 3.12+, Pygame, and Readchar.

</td>
</tr>
</table>

## ⌨ Keyboard Shortcuts

| Key | Action |
| :---: | :--- |
| <kbd>↑</kbd> / <kbd>↓</kbd> | Navigate songs |
| <kbd>Enter</kbd> | Play selected track |
| <kbd>Space</kbd> | Pause / Resume |
| <kbd>N</kbd> | Next track |
| <kbd>B</kbd> | Previous track |
| <kbd>S</kbd> | Stop playback |
| <kbd>+</kbd> | Increase volume |
| <kbd>-</kbd> | Decrease volume |
| <kbd>Q</kbd> | Quit player |

Volume is adjusted with the `+` and `-` keys. Everything in OX-Player is keyboard-driven.

## ⚙ Installation

### Requirements

- Python 3.12 or newer
- Git
- pip

### 1. Clone the repository

```bash
git clone https://github.com/oxcodexx/OX-Player.git
```

### 2. Enter the project folder

```bash
cd OX-Player
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

This installs `pygame==2.6.1` and `readchar==4.2.2`.

### 4. Add your music

Put your audio files in the `music/` folder in the project root. If the folder doesn't exist yet, create it.

**Windows (PowerShell)**

```powershell
mkdir music
```

**Linux**

```bash
mkdir -p music
```

Example layout:

```text
OX-Player/
└── music/
    ├── track-one.mp3
    ├── track-two.mp3
    └── track-three.mp3
```

### 5. Launch OX-Player

**Windows (PowerShell)**

```powershell
cd src
python -m oxplayer.main
```

**Linux**

```bash
cd src
python -m oxplayer.main
```

## ◇ Project Structure

```text
OX-Player/
├── music/
├── src/
│   └── oxplayer/
│       ├── __init__.py
│       ├── main.py
│       └── player.py
└── requirements.txt
```

| File | Purpose |
| :--- | :--- |
| `src/oxplayer/__init__.py` | Marks `oxplayer` as a Python package |
| `src/oxplayer/main.py` | Entry point, started with `python -m oxplayer.main` |
| `src/oxplayer/player.py` | Playback and volume handling |
| `requirements.txt` | Lists `pygame` and `readchar` |
| `music/` | Your local audio files |

## 📦 Dependencies

| Package | Version | Purpose |
| :--- | :--- | :--- |
| `pygame` | 2.6.1 | Audio playback |
| `readchar` | 4.2.2 | Keyboard input |

## 👨‍💻 Developer

<div align="center">

<img src="assets/coffee.svg" alt="Animated coffee cup" width="420" />

**Buy the Developer a Coffee**

*Fuel the code. Keep the music playing.*

<a href="#-developer">
<img src="https://img.shields.io/badge/☕_BUY_THE_DEVELOPER_A_COFFEE-6F4E37?style=for-the-badge&labelColor=0B0F14" alt="Buy the Developer a Coffee" />
</a>

</div>

Built by **OmneX**. [View the GitHub profile](https://github.com/oxcodexx)

<img src="https://readme-svg-wave-divider-generator.vercel.app/wave?type=smooth&color_top=112827&color_bottom=00D9FF&height=75&amplitude=18&frequency=1.2&layers=2" alt="" width="100%" />
