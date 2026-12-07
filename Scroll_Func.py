import time as tm
def scroll(text, delay=0.08): #makes a text scoll function
     for char in text:
        print(char, end="", flush=True)
        tm.sleep(delay)