import pygame
import time

def init_audio(music_file):
    pygame.mixer.init()
    pygame.mixer.music.load(music_file)
    pygame.mixer.music.play(loops=-1)

    return time.time()  