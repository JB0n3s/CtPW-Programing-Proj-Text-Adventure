typing = False

def type_text(text, i=0, delay=35, on_done=None): #type_text function types text into window one character at a time
    global typing #global variable to use for every time function is called
    typing = i < len(text)# iterater
    if typing: #makes sure the text will print without player interupting it
        storytext.config(state="normal")
        storytext.insert("end", text[i])
        storytext.see("end")
        storytext.config(state="disabled")
        window.after(delay, type_text, text, i + 1, delay, on_done)
    elif on_done: #redundency
        on_done()

def scroll_file(filename, delay=35, on_done=None):#iterates through the file and cleans it so tyep_text can use it
    try:
        with open(filename, encoding="utf-8") as f:
            text = f.read().strip()
    except FileNotFoundError:
        text = f"(missing file: {filename})"
    type_text(text + "\n", delay=delay, on_done=on_done)