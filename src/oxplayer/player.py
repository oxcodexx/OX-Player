
import os

os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = 'hide'

import pygame


def init_player():
    pygame.mixer.init()


def play_music(folder, song):
    file_path = os.path.join(folder, song)

    try:
        pygame.mixer.music.load(file_path)
        pygame.mixer.music.play()
        return True

    except pygame.error as e:
        print('Playback Error:', e)
        return False


def pause_music():
    pygame.mixer.music.pause()


def resume_music():
    pygame.mixer.music.unpause()


def stop_music():
    pygame.mixer.music.stop()


def set_volume(volume):
    pygame.mixer.music.set_volume(volume)


def is_playing():
    return pygame.mixer.music.get_busy()


def quit_player():
    pygame.mixer.music.stop()
    pygame.mixer.quit()
