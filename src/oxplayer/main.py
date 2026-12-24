
import os
import readchar

from .player import (
    init_player,
    play_music,
    pause_music,
    resume_music,
    stop_music,
    set_volume,
    is_playing,
    quit_player
)


r = '\033[1;91m'
p = '\033[1;95m'
y = '\033[1;93m'
g = '\033[1;92m'
n = '\033[1;00m'
b = '\033[1;94m'
c = '\033[1;96m'


icon = '♪'

D = f'\033[1;92m[\033[1;00m{icon}\033[1;92m]\033[1;93m'
E = '\033[1;92m[\033[1;00m×\033[1;92m]\033[1;91m'
A = '\033[1;92m[\033[1;00m+\033[1;92m]\033[1;92m'
C = '\033[1;92m[\033[1;00m</>\033[1;92m]\033[92m'

lm = '\033[96m▱▱▱▱▱▱▱▱▱▱▱▱\033[0m' + icon + '\033[96m▱▱▱▱▱▱▱▱▱▱▱▱\033[1;00m'
dm = '\033[93m▱▱▱▱▱▱▱▱▱▱▱▱\033[0m' + icon + '\033[93m▱▱▱▱▱▱▱▱▱▱▱▱\033[1;00m'


def main():
    try:
        init_player()

    except Exception as e:
        print(f'{E} Initialization Error: {e}{n}')
        return

    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    folder = os.path.join(base_dir, 'music')

    if not os.path.isdir(folder):
        print(f'{E} Music folder not found{n}')
        quit_player()
        return

    mp3_files = []

    for file in os.listdir(folder):
        if file.lower().endswith('.mp3'):
            mp3_files.append(file)

    mp3_files.sort(key=str.lower)

    if not mp3_files:
        print(f'{E} No songs found{n}')
        quit_player()
        return

    selected = 0
    current_song = None
    paused = False
    volume = 0.5

    set_volume(volume)

    try:
        while True:
            os.system('cls' if os.name == 'nt' else 'clear')

            print('\n  \033[46m\033[1;30m 「 Coded By OmneX 」 \033[0m\n')
            print(f'  {lm}\n')

            # Controls
            print(f'  {c}CONTROLS{n}')
            print(f'  {b}↑ / ↓{n}  Select       {b}ENTER{n}  Play')
            print(f'  {b}SPACE{n}  Pause        {b}N / B{n}  Next / Previous')
            print(f'  {b}S{n}     Stop         {b}+ / -{n}  Volume')
            print(f'  {b}Q{n}     Quit')

            print(f'\n  {dm}')

            # Library
            print(f'\n  {y}LIBRARY{n} {g}[{len(mp3_files)} tracks]{n}\n')

            for index, song in enumerate(mp3_files):
                if index == selected:
                    print(f'  {c}❯ {song}{n}')
                else:
                    print(f'    {song}')

            print(f'\n  {lm}')

            # Now Playing
            print(f'\n  {c}NOW PLAYING{n}\n')

            if current_song is not None:
                print(f'  {p}{mp3_files[current_song]}{n}')

                if paused:
                    print(f'  {y}● PAUSED{n}')
                else:
                    print(f'  {A} ● PLAYING{n}')

            else:
                print(f'  {E} Nothing playing{n}')

            # Volume
            print(f'\n  {c}VOLUME{n}  {y}{int(volume * 100)}%{n}')

            print(f'\n  {dm}')
            

            # Keyboard input
            key = readchar.readkey()

            if key == readchar.key.UP:
                selected = (selected - 1) % len(mp3_files)

            elif key == readchar.key.DOWN:
                selected = (selected + 1) % len(mp3_files)

            elif key in (readchar.key.ENTER, '\r', '\n'):
                if play_music(folder, mp3_files[selected]):
                    current_song = selected
                    paused = False

            elif key == ' ' and current_song is not None:
                if paused:
                    resume_music()
                    paused = False

                elif is_playing():
                    pause_music()
                    paused = True

            elif key.lower() == 'n':
                selected = (selected + 1) % len(mp3_files)

                if play_music(folder, mp3_files[selected]):
                    current_song = selected
                    paused = False

            elif key.lower() == 'b':
                selected = (selected - 1) % len(mp3_files)

                if play_music(folder, mp3_files[selected]):
                    current_song = selected
                    paused = False

            elif key.lower() == 's':
                stop_music()
                current_song = None
                paused = False

            elif key in ('+', '='):
                volume = min(1.0, round(volume + 0.1, 1))
                set_volume(volume)

            elif key in ('-', '_'):
                volume = max(0.0, round(volume - 0.1, 1))
                set_volume(volume)

            elif key.lower() == 'q':
                break

            # Check if song has finished
            if current_song is not None and not paused:
                if not is_playing():
                    current_song = None

    except KeyboardInterrupt:
        pass

    finally:
        quit_player()


if __name__ == '__main__':
    main()
