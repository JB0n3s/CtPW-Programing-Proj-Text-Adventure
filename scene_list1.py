
scenes ={
    "start": {
        "text": "Type start to begin!",
        "image": "title.txt",
        "music": "",
        "sfx": "",
        "sfxdelay": "",
        "choices":{
            "start": ("begin run!", "wakeup"),
            "credits": ("veiw credits", "end"),
        },
    },
    "wakeup": {
        "text": "1wakeup.txt",
        "image": "cabin.png",
        "music": "",
        "sfx": "",
        "sfxdelay": "",
        "choices":{
            "a": ("Pull the string", "cellar"),
            "b": ("Continue walking in the dark", "cellar"),
        },
    },
    "cellar": {
        "text": "2cellarlights.txt",
        "image": "cellar.png",
        "music": "",
        "sfx": "",
        "sfxdelay": "",
        "choices":{
            "a": ("Walk toward the ladder.", "ladder"),
            "b": ("Walk toward the shelf", "shelf"),
            "c": ("Walk toward the kegs.", "kegs"),
        },   
    },
    "ladder": {
        "text": "You climb up and try the trapdoor, but it's locked.\nThere must be a key somewhere.",
        "image": "ladder.png",
        "music": "",
        "sfx": "",
        "sfxdelay": "",        
        "choices":{
            "a": ("Turn Back.", "cellar"),
        }, 
    },
    "shelf": {
        "text": "You approach the shelf and notice a pack of matches lying on the floor. \nYou pick them up and use them to light the lantern.",
        "image": "shelf.png",
        "music": "",
        "sfx": "",
        "sfxdelay": "",        
        "choices":{
            "a": ("Turn back and look around.", "cellar2"),
        },   
    },
    "kegs": {
        "text": "In the dim light, you can't see much, maybe somthing behind the kegs. You accidentally step into the red liquid. \nAs you move around, you notice that it feels thicker than wine. Your shoes leave a trail behind you.",
        "image": "kegs.png",
        "music": "",
        "sfx": "",
        "sfxdelay": "",
        "choices":{
            "a": ("Turn Back", "cellar"),            
        },   
    },
    "cellar2": {
        "text": "2cellarlights.txt",
        "image": "cellar.png",
        "music": "",
        "sfx": "",
        "sfxdelay": "",
        "choices":{
            "a": ("Walk toward the ladder.", "ladder"),
            "b": ("Walk toward the shelf", "shelf"),
            "c": ("Walk toward the kegs", "kegs2"),
        },   
    },
    "kegs2": {
        "text": "phase1.if.1.kegs.txt",
        "image": "kegs2.png",
        "music": "",
        "sfx": "",
        "sfxdelay": "",
        "choices":{
            "a": ("Examine the kegs more closely. ", "kegs3"),
            "b": ("Try moving the kegs.", "secrectroom"),            
        },   
    },
    "kegs3": {
        "text": "You notice the three kegs on the right are nailed together, so you can't move them individually.",
        "image": "kegs2.png",
        "music": "",
        "sfx": "",
        "sfxdelay": "",
        "choices":{
            "a": ("Try moving the kegs to the left.", "secrectroom"),            
        },   
    },
    "secrectroom": {
        "text": "phase1.if.2.movekegs.txt",
        "image": "secrectroom.png",
        "music": "",
        "sfx": "",
        "sfxdelay": "",
        "choices":{
            "a": ("Examine the hanging body parts.", "bodies"),
            "b": ("Take the keys from the nail.", "ladder2"),
            "c": ("Try opening the cabinet.", "cabinet"),
        },   
    },
    "bodies": {
        "text": "You take a closer look at the remains but quickly decide you've seen enough.",
        "image": "secrectroom.png",
        "music": "",
        "sfx": "",
        "sfxdelay": "",
        "choices":{
            "a": ("Take the keys from the nail.", "ladder2"),
            "b": ("Try opening the cabinet.", "cabinet"),
        },   
    },
    "cabinet": {
        "text": "You look through the glass and notice various knives and tools inside; \nthere appears to be a pair of bolt cutters. Unfortunately,
the cabinet is locked.",
        "image": "secrectroom.png",
        "music": "",
        "sfx": "",
        "sfxdelay": "",
        "choices":{
            "a": ("Examine the hanging body parts.", "bodies"),
            "b": ("Take the keys from the nail.", "ladder2"),
        },   
    },
    "ladder2": {
        "text": "phase1.if.3.takekeys.txt",
        "image": "ladder.png",
        "music": "",
        "sfx": "",
        "sfxdelay": "",        
        "choices":{
            "a": ("Turn Back.", "basement"),
        }, 
    },
    "#": {
        "text": ".txt",
        "image": "#.png",
        "music": "",
        "sfx": "",
        "sfxdelay": "",
        "choices":{
            "a": ("#", "s"),
            "b": ("#", "s"),
        },   
    },
}

