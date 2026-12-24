&#x20;\<div align="center">

\<img src="[https://readme-svg-typing-generator.vercel.app/api?lines=OX-PLAYER;YOUR+MUSIC.+YOUR+TERMINAL.&animation=typing&color=00E5FF&background=00000000&size=34&center=true&vCenter=true&width=850&height=100&duration=3000&pause=1200](https://readme-svg-typing-generator.vercel.app/api?lines=OX-PLAYER;YOUR+MUSIC.+YOUR+TERMINAL.\&animation=typing\&color=00E5FF\&background=00000000\&size=34\&center=true\&vCenter=true\&width=850\&height=100\&duration=3000\&pause=1200)" alt="OX-Player animated title" />

\<p>
&#x20; \<strong>A terminal music player built for people who love music and the command line.\</strong>
\</p>

\<img src="[https://img.shields.io/badge/Python-3.12+-3776AB?style=flat-square&logo=python&logoColor=white](https://img.shields.io/badge/Python-3.12+-3776AB?style=flat-square\&logo=python\&logoColor=white)" />
\<img src="[https://img.shields.io/badge/Audio-Pygame-00A86B?style=flat-square](https://img.shields.io/badge/Audio-Pygame-00A86B?style=flat-square)" />
\<img src="[https://img.shields.io/badge/Interface-Terminal-20232A?style=flat-square&logo=windowsterminal&logoColor=white](https://img.shields.io/badge/Interface-Terminal-20232A?style=flat-square\&logo=windowsterminal\&logoColor=white)" />
\<img src="[https://img.shields.io/badge/Platform-Windows%20%7C%20Linux-8A2BE2?style=flat-square](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux-8A2BE2?style=flat-square)" />

\<br />\<br />

\<a href="[https://github.com/oxcodexx/OX-Player](https://github.com/oxcodexx/OX-Player)">
&#x20; \<img src="[https://img.shields.io/badge/VIEW%20SOURCE-00D9FF?style=for-the-badge&logo=github&logoColor=black](https://img.shields.io/badge/VIEW%20SOURCE-00D9FF?style=for-the-badge\&logo=github\&logoColor=black)" />
\</a>

\<br />\<br />

\<img src="[https://readme-svg-wave-divider-generator.vercel.app/wave?type=sine&color_top=00D9FF&color_bottom=111827&height=90&amplitude=22&frequency=1.5&layers=2](https://readme-svg-wave-divider-generator.vercel.app/wave?type=sine\&color_top=00D9FF\&color_bottom=111827\&height=90\&amplitude=22\&frequency=1.5\&layers=2)" width="100%" alt="Animated audio wave divider" />

\</div>

## ♪ About OX-Player

OX-Player is a terminal-based music player written in Python.

I wanted to build something that brings a music-player experience directly into the terminal, without needing a graphical music application.

It uses Pygame for audio playback and Readchar for keyboard input. You can browse your local tracks, control playback, switch songs, and adjust volume using simple keyboard controls.

Nothing complicated. Just a terminal, your music, and a little bit of Python.

## ▰ Preview

\<div align="center">

\<!-- Replace this section with your actual OX-Player demo video/GIF when ready. -->

\<img src="[https://readme-svg-typing-generator.vercel.app/api?lines=NOW+PLAYING...;MUSIC+IN+YOUR+TERMINAL.&animation=fade&color=00E5FF&background=00000000&size=20&center=true&width=650&height=55](https://readme-svg-typing-generator.vercel.app/api?lines=NOW+PLAYING...;MUSIC+IN+YOUR+TERMINAL.\&animation=fade\&color=00E5FF\&background=00000000\&size=20\&center=true\&width=650\&height=55)" alt="Now playing animation" />

\<br />

\<strong>OX-PLAYER / TERMINAL EXPERIENCE\</strong>

\</div>

## ✦ Features

\<table>
\<tr>
\<td width="50%">
\<h3>♫ Music Playback\</h3>
Play your local music files directly from the terminal.
\</td>
\<td width="50%">
\<h3>⌨ Keyboard Controls\</h3>
Navigate and control playback without a mouse.
\</td>
\</tr>
\<tr>
\<td width="50%">
\<h3>◉ Track Navigation\</h3>
Move between your songs with simple key presses.
\</td>
\<td width="50%">
\<h3>◈ Volume Control\</h3>
Increase or decrease playback volume instantly.
\</td>
\</tr>
\<tr>
\<td width="50%">
\<h3>▣ Playback Management\</h3>
Pause, resume, and stop music whenever you want.
\</td>
\<td width="50%">
\<h3>⚡ Python Powered\</h3>
Built using Python and lightweight libraries.
\</td>
\</tr>
\</table>

## ⌨ Keyboard Shortcuts

\<div align="center">

|    Key    | Function            |
| :-------: | :------------------ |
| `↑` / `↓` | Navigate songs      |
|  `ENTER`  | Play selected track |
|  `SPACE`  | Pause / Resume      |
|    `N`    | Next track          |
|    `B`    | Previous track      |
|    `S`    | Stop playback       |
|    `+`    | Increase volume     |
|    `-`    | Decrease volume     |
|    `Q`    | Quit player         |

\</div>

\<blockquote>
\<strong>Volume control note:\</strong> OX-Player uses the keyboard for volume adjustment. Press \<code>+\</code> or \<code>-\</code> to change the volume. Ctrl + click does not increase or decrease the volume — that's simply not how this player works.
\</blockquote>

## ⚙ Installation

### Requirements

- Python 3.12 or newer
- Git
- pip

### 1. Clone the repository

```bash
git clone https://github.com/oxcodexx/OX-Player.git
```

### 2. Enter the project directory

```bash
cd OX-Player
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Add your music

Put your audio files inside the `music` directory in the project root.

If it doesn't exist, create it.

**Windows (PowerShell)**

```powershell
mkdir music
```

**Linux**

```bash
mkdir -p music
```

Example:

```text
OX-Player/
├── music/
│   ├── track-one.mp3
│   ├── track-two.mp3
│   └── track-three.mp3
```

### 5. Launch OX-Player

From the project root, run:

```bash
cd src
python -m oxplayer.main
```

\<div align="center">

\<strong>That's it. You're ready to play.\</strong>

\</div>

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

\<div align="center">

\<a href="[https://www.python.org/](https://www.python.org/)">   \<img src="[https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-3776AB?style=for-the-badge\&logo=python\&logoColor=white)" /> \</a> \<a href="[https://www.pygame.org/](https://www.pygame.org/)">   \<img src="[https://img.shields.io/badge/Pygame-00A86B?style=for-the-badge](https://img.shields.io/badge/Pygame-00A86B?style=for-the-badge)" /> \</a> \<a href="[https://pypi.org/project/readchar/](https://pypi.org/project/readchar/)">   \<img src="[https://img.shields.io/badge/Readchar-444444?style=for-the-badge](https://img.shields.io/badge/Readchar-444444?style=for-the-badge)" /> \</a>

\</div>

## 📦 Dependencies

The project uses:

| Package    | Purpose        |
| ---------- | -------------- |
| `pygame`   | Audio playback |
| `readchar` | Keyboard input |

Install everything with:

```bash
pip install -r requirements.txt
```

## 👨‍💻 Developer

\<div align="center">

\<img src="[https://readme-svg-typing-generator.vercel.app/api?lines=BUILT+BY+OMNEX;MADE+WITH+PYTHON.&animation=typing&color=00D9FF&background=00000000&size=22&center=true&width=550&height=65](https://readme-svg-typing-generator.vercel.app/api?lines=BUILT+BY+OMNEX;MADE+WITH+PYTHON.\&animation=typing\&color=00D9FF\&background=00000000\&size=22\&center=true\&width=550\&height=65)" alt="Developer animation" />

\<strong>OmneX\</strong>

\<a href="[https://github.com/oxcodexx](https://github.com/oxcodexx)">GitHub Profile\</a>

\<br />\<br />

\<img src="[https://readme-svg-wave-divider-generator.vercel.app/wave?type=smooth&color_top=111827&color_bottom=00D9FF&height=75&amplitude=18&frequency=1.2&layers=2](https://readme-svg-wave-divider-generator.vercel.app/wave?type=smooth\&color_top=111827\&color_bottom=00D9FF\&height=75\&amplitude=18\&frequency=1.2\&layers=2)" width="100%" alt="Wave footer" />

\<h3>Keep the music playing. ♪\</h3>

\<sub>OX-CODEX · 2026\</sub>

\</div>
