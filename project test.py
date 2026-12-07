import tkinter as tk
from PIL import Image, ImageTk

#TEXT EDITS
scenes ={
    "start": {
        "text": "You wake up in a dark cabin. The door creaks open on its own...",
        "image": "cabin.png",
        "choices":{
            "a": ("go up"),
            "b": ("turn on light"),
        },
    },
    "end": {
    "text": "###",
        "image": "###.png",
        "choices":
            "a": ("###"),
            "b": ("###"),
    },
}





window = tk.Tk()
window.title("Horror Game")
window.geometry("1500x700")

window.columnconfigure(0, weight=1)
window.columnconfigure(1, weight=1)
window.rowconfigure(0, weight=1)



# Left panel
leftframe = tk.Frame(window, bg="#222222")
leftframe.grid(row=0, column=0, sticky="nsew")

imagelabel = tk.Label(leftframe, text="IMAGES")   
imagelabel.pack()



# Right panel
rightframe = tk.Frame(window, bg="#444444")
rightframe.grid(row=0, column=1, sticky="nsew")

rightlabel = tk.Label(rightframe, text="STORY")
rightlabel.pack()

inputframe = tk.Frame(rightframe)
inputframe.pack(side="bottom", fill="x")

messagelabel = tk.Label(inputframe, text="INPUT")
messagelabel.pack(anchor="w")

entry = tk.Entry(inputframe)
entry.pack(fill="x")


storytext = tk.Text(rightframe, wrap="word", state="disabled")
storytext.pack(fill="both", expand=True)

currentscene = "start"

#FUNCTIONS

def showscene(name):
    global currentscene
    currentscene = name
    scene = scenes[name]

 #text

 #images


def submit(event):
    answer = entry.get().strip().lower()
    entry.delete(0, "end")
    choices = scenes[currentscene]["choices"]
    if answer in choices:
        showscene(choices[answer][1])


entry.bind("<Return>", submit)
showscene("start")
window.mainloop()
