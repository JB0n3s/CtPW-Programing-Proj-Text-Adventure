from adventurelib import *
import adventurelib as al
import time as tm
import random
from playsound3 import playsound

#       TO DO LIST
#       - find another sound library better than pysound (probably sounddevice and soundfile)
#       - work on bags for rooms and inventory
#       - make rooms
#       - 
def no_matches(command): #different responses to a command being unable to complete
    print(random.choice([
        'You are unable to do so.',
        'Impossible action.',
        'Nice Try Bucko.'
    ]))
al.no_command_matches = no_matches
def scroll(text, delay=0.08): #makes a text scoll function
     for char in text:
        print(char, end="", flush=True)
        tm.sleep(delay)
inventory = Bag("Banana""Deez Nuts"
                )#class system from adventure lib that acts as a list of stored itmes
beep = open('beep.mp3') #testing sound library but it high key is buns, need to find a new one
for i in range(0,5):
    playsound('beep.mp3')
    tm.sleep(0.1)

@when ("kobain")#testing scroll function I made and if the .txt file works n that shit fuckin does
def kobain():
        with open("Kobain.txt") as kobainf:
            kobain = kobainf.read()
        scroll(kobain)
@when ("take THING")
def take(thing):
    if inventory.find(thing):
        scroll(f"you take the {thing}")
        return
    else:
        scroll(f"you already took the {thing}")

start()
