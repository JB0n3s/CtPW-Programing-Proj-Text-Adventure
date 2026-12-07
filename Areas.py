from Scroll_Func import *
import time as t
from adventurelib import *
import adventurelib as al
def start():
    with open("Title.txt") as tit:
             title_graphic = tit.read()
             for line in title_graphic.splitlines():
                print(line, flush=True)
                tm.sleep(.15)

@when("north", direction='north')
@when('south', direction='south')
@when('east',direction='east')
@when('west',direction='west')
#def ECellar():
#    with open(""):
#def NCellar():
#    with open(""):
#def SCellar():
#    with open(""):
def direcselcel():
    scroll("Where yould you like to go?\nA: North\nB: South\nC: East\nD: West\n")
    choice = input(">").lower().strip()
    if choice in ("north","n"):

          
    return choice
    
def wakeup():
    
    scroll("You wake up in a dark room. You cant really make out anything\n")#needs to be opened text file
    #play sound function here
    #image boot here
    scroll("\nWould you like to look around 'yes' or 'no'\n")
    x = input(">").lower().strip()
    if x in ("yes","y"):
         direcselcel()
    else:
         scroll("You choose to stay still\n")
         tm.sleep(3)
         scroll("You get bord and decide to turn around.\n")
         direcselcel()
         print(repr(x))

wakeup()
