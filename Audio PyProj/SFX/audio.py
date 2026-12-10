import os
import pygame

BASE = os.path.dirname(os.path.abspath(__file__))
pygame.mixer.init()
_sfx_cache = {}

def play_ambience(name):
    path = os.path.join(BASE, "ambience", name)
    pygame.mixer.music.load(path)
    pygame.mixer.music.play(-1)

def stop_ambience():
    pygame.mixer.music.stop()

def play_sfx(name):
    if name not in _sfx_cache:
        _sfx_cache[name] = pygame.mixer.Sound(os.path.join(BASE, "sfx", name))
    _sfx_cache[name].play()
