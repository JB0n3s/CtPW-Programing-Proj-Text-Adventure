import tkinter as tk
from PIL import Image, ImageTk
from scene_list3 import scenes
import pygame as py
from audio import *
import os 

##WINDOW

# -- Builds Window
window = tk.Tk()
window.title("Bro Let Me Out")#Window Title
window.geometry("1600x700") #Window Size

##
# -- File Path
BASE = os.getcwd()
txt_files = os.path.join(BASE, "Text_Files")
pic_files = os.path.join(BASE, "images")

#Configures bounds for window
window.columnconfigure(0, weight=1)
window.columnconfigure(1, weight=25)
window.rowconfigure(0, weight=1)

# -- Image Window
image = tk.Label(window, font=("Menlo", 7), justify="left", anchor="nw")
image.grid(row=0, column=0)

# -- Text Entry Box Location
rightframe = tk.Frame(window)
rightframe.grid(row=0, column=1, sticky="nsew")

# -- Story Window -text printed here
storytext = tk.Text(rightframe, wrap="word",
                    font=("Academy Engraved LET",20,), padx=20, pady=20)#location of window
storytext.pack(fill="both", expand=True)

# -- Text Entry Box
entry = tk.Entry(rightframe, font=("Academy Engraved LET",20,))#location
entry.pack(fill="x")
entry.focus_set()


currentscene = "start"
typing = False
pending_sfx=[] # que list for audio   
inventory = set()#inventory collection


##FUNCTIONS


# --Text Scroller - scrolls the text being displayed in the story window
def scroll_text(text, i=0, delay=1, on_done=None):#iterates through characters and delays the display of them
    global typing #global variable to make sure text is still scrolling
    typing = i < len(text) #iterater
    if typing:#makes sure the player cant interupt the story being typed
        storytext.config(state="normal")
        storytext.insert("end", text[i])
        storytext.see("end")#allows the index to be visible
        storytext.config(state="disabled")
        window.after(delay, scroll_text, text, i + 1, delay, on_done)
    elif on_done:
        on_done()

# -- Text Loader - makes sure text file is properly formatted for scroller
def load_text(name):
    if isinstance(name, list):
        return "\n\n".join(load_text(piece)for piece in name)
    if name.endswith(".txt"):
        path = os.path.join(txt_files, name)    #file path
        try:
            with open(path, encoding = "utf-8") as f:    #opens and formats
                return f.read().strip()
        except FileNotFoundError:    #missing content
            return f"(missing file:{path})"
    return name

# -- Cancel SFX - cancels the sfx & clears que
def cancel_sfx():
    for fx in pending_sfx:
        window.after_cancel(fx)
    pending_sfx.clear()

# -- SFX Player - plays sfx and makes que to play in order & delays for given dictionary string
def play_scene_sfx(sfx):
    if not sfx:
        return 
    if isinstance(sfx, str):#checks to see if the type is correct
        sfx = [(sfx,0)]
    for name, delay in sfx:
            pending_sfx.append(window.after(delay, play_sfx, name))

        
def visible_choices(scene):
    shown = {}
    for letter, choice in scene["choices"].items():
        need = scene.get("need", {}).get(letter)
        hide = scene.get("hide_if", {}).get(letter)
        required = need if isinstance(need, list) else ([need] if need else []) #handles the list of needs/hides
        hidden_by = hide if isinstance(hide, list) else ([hide] if hide else [])
        if any(item not in inventory for item in required):
            continue                      # don't have the item yet
        if hidden_by and all(item in inventory for item in hidden_by):
            continue                      # already used it
        shown[letter] = choice
    return shown

    
# -- Body - The body of the code, takes all dictonary inputs and loads them acordingly [text, images, music, delay]
def showscene(name):
    global currentscene
    if name not in scenes: #missng content
        scroll_text(f"\n(the scene '{name}' isn't written yet)\n")
        return
    if name == "start": inventory.clear()
 #Globals 
    cancel_sfx()
    currentscene = name
    scene = scenes[name]

    if "give" in scene:
        inventory.add(scene["give"])

    # -- Text Loader & Scroller
    text = load_text(scene["text"]) + "\n\n"
    for letter, (label, target) in visible_choices(scene).items():
        text += letter + ") " + label + "\n"
    
    storytext.config(state="normal")    # unlock txt box
    storytext.delete("1.0", "end")
    storytext.config(state="disabled")  # lock again
    scroll_text(text)

    # -- Image Loader
    pic = scene.get("image")#reads dictionary entry for image
    if pic:
        pic_path = os.path.join(pic_files, pic)
        if pic.endswith(".txt"):
            try:
                with open(pic_path, encoding="utf-8") as f:
                    image.config(image="", text=f.read())
            except FileNotFoundError:
                image.config(image="", text=f"(missing {pic_path})")
            image.image = None   
        else:
            try:
                picopen = Image.open(pic_path)
                picopen.thumbnail((1000, 1000))
                photo = ImageTk.PhotoImage(picopen, master=window)
                image.config(image=photo, text="")
                image.image = photo
            except FileNotFoundError:#missing content
                image.config(image="", text=f"(missing {pic_path})")
    # -- Music Loader
    music = scene.get("music")
    if music =="stop":
        stop_ambiance()
    else:
        try:
            play_ambiance(music)
        except (FileNotFoundError, py.error): #missing content
            print(f"(missing {music})")
    # -- SFX Loader
    play_scene_sfx(scene.get("sfx"))



DEBUG = True    # set to False when you're done testing

def debug_command(answer):
    parts = answer.split()
    if parts[0] == "/go" and len(parts) == 2:
        showscene(parts[1])                      # jump to a scene
    elif parts[0] == "/give" and len(parts) == 2:
        inventory.add(parts[1])                  # add an item
        print("inventory:", inventory)
    elif parts[0] == "/scenes":
        print(", ".join(scenes))                 # list every scene name
    else:
        print("commands: /go scene, /give item, /scenes")



# -- 
def submit(event):
    if typing:
        return
    answer = entry.get().strip().lower()
    entry.delete(0, "end")
    
    if DEBUG and answer.startswith("/"):    # TEST LINE
        debug_command(answer)
        
        return
    choices = visible_choices(scenes[currentscene])
    if answer in choices:
        showscene(choices[answer][1])



entry.bind("<Return>", submit)
showscene("start")
window.mainloop()