import os
import pygame

## File Path shi
BASE = os.path.dirname(os.path.abspath(__file__))
audio_folder = os.path.join(BASE, "Audio_PyProj")
ambi_folder = os.path.join(audio_folder, "ambiance")
sfx_folder = os.path.join(audio_folder, "sfx")
pygame.mixer.init()
_sfx_cache = {}

# -- Play Music -- plays music from file path
def play_ambiance(name):
    if not name:
        return
    path = os.path.join(ambi_folder, name)
    try:
        pygame.mixer.music.load(path)
        pygame.mixer.music.play(-1)
    except(FileNotFoundError, pygame.error):
        print(f"missing ambiance:{path}")

# -- Stop Music -- stops the music being played
def stop_ambiance():
    pygame.mixer.music.stop()

# -- SFX Player -- plays SFX from file path
def play_sfx(name):
    if not name:#skips sfx if no sfx to play
            return
    path = os.path.join(sfx_folder,name)
    try:
        if name not in _sfx_cache:# adds file path to dictionary so it can be reused
            _sfx_cache[name] = pygame.mixer.Sound(path)
        _sfx_cache[name].play()#plays from path
    except(FileNotFoundError, pygame.error):#Missing Content
        print(f"missing file: {path}")
         

print (audio_folder)