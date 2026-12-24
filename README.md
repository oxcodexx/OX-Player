<div align="center">

<img src="https://readme-svg-typing-generator.vercel.app/api?lines=OX-PLAYER;YOUR+MUSIC.+YOUR+TERMINAL.&amp;animation=typing&amp;color=00E5FF&amp;background=00000000&amp;size=34&amp;center=true&amp;vCenter=true&amp;width=850&amp;height=100&amp;duration=3000&amp;pause=1200" alt="OX-Player animated title" />

<p><strong>A terminal music player built for people who love music and the command line.</strong></p>

<img src="https://img.shields.io/badge/Python-3.12+-3776AB?style=flat-square&amp;logo=python&amp;logoColor=white" alt="Python" />
<img src="https://img.shields.io/badge/Audio-Pygame-00A86B?style=flat-square" alt="Pygame" />
<img src="https://img.shields.io/badge/Interface-Terminal-20232A?style=flat-square&amp;logo=windowsterminal&amp;logoColor=white" alt="Terminal" />
<img src="https://img.shields.io/badge/Platform-Windows%20%7C%20Linux-8A2BE2?style=flat-square" alt="Platforms" />

<br /><br />

<a href="https://github.com/oxcodexx/OX-Player">
  <img src="https://img.shields.io/badge/VIEW_SOURCE-00D9FF?style=for-the-badge&amp;logo=github&amp;logoColor=black" alt="View source" />
</a>

<br /><br />

<img src="https://readme-svg-wave-divider-generator.vercel.app/wave?type=sine&amp;color_top=00D9FF&amp;color_bottom=111827&amp;height=90&amp;amplitude=22&amp;frequency=1.5&amp;layers=2" width="100%" alt="Animated wave divider" />

</div>

## ♪ About

OX-Player is a terminal-based music player written in Python.

I wanted to build something that brings a music-player experience directly into the terminal, without needing a separate graphical music application.

It uses Pygame for audio playback and Readchar for keyboard input. You can play local tracks, navigate through your music, manage playback, and adjust the volume using your keyboard.

Simple idea. Clean interface. Music right inside your terminal.

## ▰ Preview

<div align="center">

<img src="https://readme-svg-typing-generator.vercel.app/api?lines=NOW+PLAYING...;MUSIC+IN+YOUR+TERMINAL.&amp;animation=fade&amp;color=00E5FF&amp;background=00000000&amp;size=20&amp;center=true&amp;width=650&amp;height=55" alt="Now playing animation" />

<br />

<strong>OX-PLAYER / TERMINAL EXPERIENCE</strong>

<br /><br />

<!-- Add your actual demo GIF or video preview here. -->

</div>

## ✦ Features

<table>
<tr>
<td width="50%">
<h3>♫ Music Playback</h3>
Play local music files directly from the terminal.
</td>
<td width="50%">
<h3>⌨ Keyboard Navigation</h3>
Navigate through your music using keyboard controls.
</td>
</tr>
<tr>
<td width="50%">
<h3>◉ Track Navigation</h3>
Switch between tracks with simple key presses.
</td>
<td width="50%">
<h3>◈ Volume Control</h3>
Adjust playback volume directly from the keyboard.
</td>
</tr>
<tr>
<td width="50%">
<h3>▣ Playback Management</h3>
Pause, resume, and stop your music.
</td>
<td width="50%">
<h3>⚡ Python Powered</h3>
Built with Python and Pygame.
</td>
</tr>
</table>

## ⌨ Keyboard Shortcuts

<div align="center">

| Key | Function |
|:---:|:---|
| `↑` / `↓` | Navigate songs |
| `ENTER` | Play selected track |
| `SPACE` | Pause / Resume |
| `N` | Next track |
| `B` | Previous track |
| `S` | Stop playback |
| `+` | Increase volume |
| `-` | Decrease volume |
| `Q` | Quit player |

</div>

> **Volume control:** Use the `+` and `-` keys to adjust volume. Ctrl + click isn't used for volume control in OX-Player; all playback controls are keyboard-based.

## ⚙ Installation

### Requirements

- Python 3.12 or newer
- Git
- pip

### 1. Clone the repository

```bash
git clone https://github.com/oxcodexx/OX-Player.git
```

### 2. Navigate to the project

```bash
cd OX-Player
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Add your music

Place your audio files inside the `music` directory in the project root.

If the directory doesn't exist, create it.

**Windows (PowerShell)**

```powershell
mkdir music
```

**Linux**

```bash
mkdir -p music
```

Your music folder should look something like this:

```text
OX-Player/
└── music/
    ├── track-one.mp3
    ├── track-two.mp3
    └── track-three.mp3
```

### 5. Launch OX-Player

From the project root:

```bash
cd src
python -m oxplayer.main
```

<div align="center">

<strong>You're ready. Let the music play.</strong>

</div>

## ◈ Project Structure

```text
OX-Player/
│
├── music/
│
├── src/
│   └── oxplayer/
│       ├── __init__.py
│       ├── main.py
│       └── player.py
│
├── requirements.txt
└── README.md
```

## 🛠 Built With

<div align="center">

<a href="https://www.python.org/">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&amp;logo=python&amp;logoColor=white" alt="Python" />
</a>
<a href="https://www.pygame.org/">
  <img src="https://img.shields.io/badge/Pygame-00A86B?style=for-the-badge" alt="Pygame" />
</a>
<a href="https://pypi.org/project/readchar/">
  <img src="https://img.shields.io/badge/Readchar-444444?style=for-the-badge" alt="Readchar" />
</a>

</div>

## 📦 Dependencies

| Package | Purpose |
|:---|:---|
| `pygame` | Audio playback |
| `readchar` | Keyboard input |

Install all dependencies using:

```bash
python -m pip install -r requirements.txt
```

## 👨‍💻 Developer

<div align="center">

<img src="https://readme-svg-typing-generator.vercel.app/api?lines=BUILT+BY+OMNEX;MADE+WITH+PYTHON.&amp;animation=typing&amp;color=00D9FF&amp;background=00000000&amp;size=22&amp;center=true&amp;width=550&amp;height=65" alt="Built by OmneX" />

<h3>OmneX</h3>

<a href="https://github.com/oxcodexx">GitHub Profile</a>

<br /><br />

<img src="https://readme-svg-wave-divider-generator.vercel.app/wave?type=smooth&amp;color_top=111827&amp;color_bottom=00D9FF&amp;height=75&amp;amplitude=18&amp;frequency=1.2&amp;layers=2" width="100%" alt="Animated footer wave" />

<h3>Keep the music playing. ♪</h3>

<sub>OX-CODEX · 2026</sub>

</div>
