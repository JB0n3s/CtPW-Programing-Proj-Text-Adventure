
# "text" can be typed text, a .txt filename, or a LIST of those (shown in order)
# "hide_if": {"a": "item"} hides choice a once you own the item
# "need": {"a": "item"} hides choice a until you own the item

scenes ={
    "start": {
        "text": "Type start to begin!",
        "image": "title.txt",
        "music": "",
        "sfx": "",
        "choices":{
            "start": ("begin run!", "wakeup"),
            "credits": ("view credits", "credits"),
        },
    },
    "credits": {
        "text": "CTPW Final Project\n\nCredits: (add names here)",
        "image": "title.txt",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Back to title", "start"),
        },
    },

# PHASE 1 ================


    "wakeup": {
        "text": "1wakeup.txt",
        "image": "cabin.png",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Pull the string", "cellar"),
            "b": ("Continue walking in the dark", "death_dark"),
        },
    },
    "death_dark": {
        "text": "You stumble into something in the darkness.\n\nYou never make it out alive.\n\nYOU HAVE DIED.",
        "image": "death.png",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Play again", "start"),
        },
    },
    "cellar": {
        "text": "2cellarlights.txt",
        "image": "cellar.png",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Walk toward the ladder.", "cellar_ladder"),
            "b": ("Walk toward the shelf.", "cellar_shelf"),
            "c": ("Walk toward the kegs.", "cellar_kegs"),
        },
    },
    "cellar_ladder": {
        "text": "You climb the ladder and try the trapdoor, but it's locked.\nThere must be a key somewhere.\n\nYou climb back down and turn around.",
        "image": "cellar.png",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Walk toward the ladder.", "cellar_ladder"),
            "b": ("Walk toward the shelf.", "cellar_shelf"),
            "c": ("Walk toward the kegs.", "cellar_kegs"),
        },
    },
    "cellar_kegs": {
        "text": "In the dim light, you can't see much. You accidentally step into the red liquid.\nAs you move around, you notice that it feels thicker than wine. Your shoes leave a trail behind you.\n\nYou back away and turn around.",
        "image": "cellar.png",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Walk toward the ladder.", "cellar_ladder"),
            "b": ("Walk toward the shelf.", "cellar_shelf"),
            "c": ("Walk toward the kegs.", "cellar_kegs"),
        },
    },
    "cellar_shelf": {
        "text": ["You approach the shelf and notice a pack of matches lying on the floor.\nYou pick them up and use them to light the lantern.\n\nWith the lantern lit, you look around the cellar again.", "TXT_cellar_lit.txt"],
        "image": "cellar.png",
        "give": "lantern",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Walk toward the ladder.", "cellar2_ladder"),
            "b": ("Walk toward the kegs.", "kegs2"),
        },
    },
    "cellar2_ladder": {
        "text": "You climb the ladder and try the trapdoor, but it's locked.\nThere must be a key somewhere.\n\nYou climb back down and turn around.",
        "image": "cellar.png",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Walk toward the ladder.", "cellar2_ladder"),
            "b": ("Walk toward the kegs.", "kegs2"),
        },
    },
    "kegs2": {
        "text": "phase1.if.1.kegs.txt",
        "image": "kegs2.png",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Examine the kegs more closely.", "kegs3"),
            "b": ("Try moving the kegs.", "secretroom"),
        },
    },
    "kegs3": {
        "text": "You notice the three kegs on the right are nailed together, so you can't move them individually.",
        "image": "kegs2.png",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Try moving the kegs to the left.", "secretroom"),
        },
    },
    "secretroom": {
        "text": "phase1.if.2.movekegs.txt",
        "image": "secretroom.png",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Examine the hanging body parts.", "secretroom_bodies"),
            "b": ("Examine the locked cabinet.", "secretroom_cabinet"),
            "c": ("Take the keys from the nail.", "takekeys"),
        },
    },
    "secretroom_bodies": {
        "text": "You take a closer look at the remains but quickly decide you've seen enough.\n\nYou turn away and look around the room again.",
        "image": "secretroom.png",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Examine the hanging body parts.", "secretroom_bodies"),
            "b": ("Examine the locked cabinet.", "secretroom_cabinet"),
            "c": ("Take the keys from the nail.", "takekeys"),
        },
    },
    "secretroom_cabinet": {
        "text": "You look through the glass and notice various knives and tools inside; there appears to be a pair of bolt cutters.\nUnfortunately, the cabinet is locked, and you don't have the key.\n\nYou turn away and look around the room again.",
        "image": "secretroom.png",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Examine the hanging body parts.", "secretroom_bodies"),
            "b": ("Examine the locked cabinet.", "secretroom_cabinet"),
            "c": ("Take the keys from the nail.", "takekeys"),
        },
    },
    "takekeys": {
        "text": "phase1.if.3.takekeys.txt",
        "image": "ladder.png",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Continue.", "basement"),
        },
    },


 # PHASE 2 ================
    
    "basement": {
        "text": "3enterbasement.txt",
        "image": "basement.png",
        "music": "",
        "sfx": "",
        "hide_if": {"c": "knife"},
        "choices":{
            "a": ("Try pulling the staircase rope.", "basement_rope"),
            "b": ("Examine the wooden crates.", "crates"),
            "c": ("Examine the cardboard boxes.", "boxes"),
            "d": ("Examine the wash basin.", "basement_basin"),
        },
    },
    "basement_rope": {
        "text": "You reach up and jump, but the rope is still too high. You can't reach it.\n\nYou turn away and look around the room again.",
        "image": "basement.png",
        "music": "",
        "sfx": "",
        "hide_if": {"c": "knife"},
        "choices":{
            "a": ("Try pulling the staircase rope.", "basement_rope"),
            "b": ("Examine the wooden crates.", "crates"),
            "c": ("Examine the cardboard boxes.", "boxes"),
            "d": ("Examine the wash basin.", "basement_basin"),
        },
    },
    "basement_basin": {
        "text": "You approach the basin and notice that it is old and dirty.\nThere doesn't appear to be anything useful inside.\n\nYou turn away and look around the room again.",
        "image": "basement.png",
        "music": "",
        "sfx": "",
        "hide_if": {"c": "knife"},
        "choices":{
            "a": ("Try pulling the staircase rope.", "basement_rope"),
            "b": ("Examine the wooden crates.", "crates"),
            "c": ("Examine the cardboard boxes.", "boxes"),
            "d": ("Examine the wash basin.", "basement_basin"),
        },
    },
    "crates": {
        "text": "You walk over and inspect the crates more closely. Several are strapped together, and the straps look too thick to pull apart by hand.\nBehind the stack, you notice something long and metallic sticking out.",
        "image": "basement.png",
        "music": "",
        "sfx": "",
        "hide_if": {"a": "crowbar"},
        "need": {"b": "knife"},
        "choices":{
            "a": ("Pull the object out.", "basement_crowbar"),
            "b": ("Cut the straps with the knife.", "cutstraps"),
            "c": ("Leave it alone.", "basement_crates_leave"),
        },
    },
    "basement_crowbar": {
        "text": "You pull the object out. It's a crowbar that was hidden behind the crates.\n\nYou take the crowbar and look around the room again.",
        "image": "basement.png",
        "give": "crowbar",
        "music": "",
        "sfx": "",
        "hide_if": {"c": "knife"},
        "choices":{
            "a": ("Try pulling the staircase rope.", "basement_rope"),
            "b": ("Examine the wooden crates.", "crates"),
            "c": ("Examine the cardboard boxes.", "boxes"),
            "d": ("Examine the wash basin.", "basement_basin"),
        },
    },
    "basement_crates_leave": {
        "text": "You step away from the crates. You can return to them later.\n\nYou look around the room again.",
        "image": "basement.png",
        "music": "",
        "sfx": "",
        "hide_if": {"c": "knife"},
        "choices":{
            "a": ("Try pulling the staircase rope.", "basement_rope"),
            "b": ("Examine the wooden crates.", "crates"),
            "c": ("Examine the cardboard boxes.", "boxes"),
            "d": ("Examine the wash basin.", "basement_basin"),
        },
    },
    "boxes": {
        "text": "phase2.if.1.cardboardbox.txt",
        "image": "basement.png",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Open the toolbox.", "basement_knife"),
            "b": ("Leave the toolbox alone.", "basement_boxes_leave"),
        },
    },
    "basement_knife": {
        "text": "You open the toolbox and find a knife inside, along with a few miscellaneous tools.\n\nYou take the knife and look around the room again.",
        "image": "basement.png",
        "give": "knifes",
        "music": "",
        "sfx": "",
        "hide_if": {"c": "knife"},
        "choices":{
            "a": ("Try pulling the staircase rope.", "basement_rope"),
            "b": ("Examine the wooden crates.", "crates"),
            "c": ("Examine the cardboard boxes.", "boxes"),
            "d": ("Examine the wash basin.", "basement_basin"),
        },
    },
    "basement_boxes_leave": {
        "text": "You step away from the toolbox. You can return to it later.\n\nYou look around the room again.",
        "image": "basement.png",
        "music": "",
        "sfx": "",
        "hide_if": {"c": "knife"},
        "choices":{
            "a": ("Try pulling the staircase rope.", "basement_rope"),
            "b": ("Examine the wooden crates.", "crates"),
            "c": ("Examine the cardboard boxes.", "boxes"),
            "d": ("Examine the wash basin.", "basement_basin"),
        },
    },
    "cutstraps": {
        "text": "You take out the knife and carefully cut through the straps holding the crates together.\nOnce the straps are removed, you can begin rearranging them.",
        "image": "basement.png",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Rearrange the crates.", "rearrange"),
            "b": ("Leave the crates where they are.", "basement_cutstraps_leave"),
        },
    },
    "basement_cutstraps_leave": {
        "text": "You leave the crates where they are. You can come back to this later.\n\nYou look around the room again.",
        "image": "basement.png",
        "music": "",
        "sfx": "",
        "hide_if": {"c": "knife"},
        "choices":{
            "a": ("Try pulling the staircase rope.", "basement_rope"),
            "b": ("Examine the wooden crates.", "crates"),
            "c": ("Examine the cardboard boxes.", "boxes"),
            "d": ("Examine the wash basin.", "basement_basin"),
        },
    },
    "rearrange": {
        "text": "phase2.if.2.rearrangeboxz.txt",
        "image": "basement.png",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Go upstairs.", "livingroom"),
        },
    },

# PHASE 3 ==================

    
    "livingroom": {
        "text": "4enterlivingroom.txt",
        "image": "livingroom.png",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Examine the couches.", "livingroom_couches"),
            "b": ("Examine the front door.", "door"),
            "c": ("Light the oil lamp.", "livingroom_lamp"),
            "d": ("Examine the picture.", "livingroom_picture"),
            "e": ("Examine the fireplace.", "livingroom_fireplace"),
            "f": ("Examine the bookshelf.", "livingroom_bookshelf"),
            "g": ("Go to the bedroom.", "bedroom"),
        },
    },
    "livingroom_couches": {
        "text": "You look between the cushions but don't find anything particularly useful.\n\nYou turn away and look around the living room again.",
        "image": "livingroom.png",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Examine the couches.", "livingroom_couches"),
            "b": ("Examine the front door.", "door"),
            "c": ("Light the oil lamp.", "livingroom_lamp"),
            "d": ("Examine the picture.", "livingroom_picture"),
            "e": ("Examine the fireplace.", "livingroom_fireplace"),
            "f": ("Examine the bookshelf.", "livingroom_bookshelf"),
            "g": ("Go to the bedroom.", "bedroom"),
        },
    },
    "livingroom_lamp": {
        "text": "You use your carried lantern to light the oil lamp.\nThe living room becomes brighter, making it easier to see your surroundings.\n\nYou turn away and look around the living room again.",
        "image": "livingroom.png",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Examine the couches.", "livingroom_couches"),
            "b": ("Examine the front door.", "door"),
            "c": ("Light the oil lamp.", "livingroom_lamp"),
            "d": ("Examine the picture.", "livingroom_picture"),
            "e": ("Examine the fireplace.", "livingroom_fireplace"),
            "f": ("Examine the bookshelf.", "livingroom_bookshelf"),
            "g": ("Go to the bedroom.", "bedroom"),
        },
    },
    "livingroom_picture": {
        "text": "You take a closer look at the creepy picture. It's of a man named Krishna.\nHe appears to be staring directly at you. Something about the picture makes you uncomfortable.\n\nYou turn away and look around the living room again.",
        "image": "livingroom.png",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Examine the couches.", "livingroom_couches"),
            "b": ("Examine the front door.", "door"),
            "c": ("Light the oil lamp.", "livingroom_lamp"),
            "d": ("Examine the picture.", "livingroom_picture"),
            "e": ("Examine the fireplace.", "livingroom_fireplace"),
            "f": ("Examine the bookshelf.", "livingroom_bookshelf"),
            "g": ("Go to the bedroom.", "bedroom"),
        },
    },
    "livingroom_fireplace": {
        "text": "You notice a half-burnt note sitting inside the fireplace. You carefully pick it up and try to read what remains.\nMost of the paper has been burned away, making it difficult to understand. You can still make out a few words, but you'll need to investigate further to understand what they mean.\n\nYou turn away and look around the living room again.",
        "image": "livingroom.png",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Examine the couches.", "livingroom_couches"),
            "b": ("Examine the front door.", "door"),
            "c": ("Light the oil lamp.", "livingroom_lamp"),
            "d": ("Examine the picture.", "livingroom_picture"),
            "e": ("Examine the fireplace.", "livingroom_fireplace"),
            "f": ("Examine the bookshelf.", "livingroom_bookshelf"),
            "g": ("Go to the bedroom.", "bedroom"),
        },
    },
    "livingroom_bookshelf": {
        "text": "You pull out a few books and flip through their pages. The bookshelf contains several titles: Human Anatomy, Active Calculus, Matter & Interactions, Infinite Powers.\nYou aren't sure why someone would have such a specific collection of books in this cabin.\n\nYou turn away and look around the living room again.",
        "image": "livingroom.png",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Examine the couches.", "livingroom_couches"),
            "b": ("Examine the front door.", "door"),
            "c": ("Light the oil lamp.", "livingroom_lamp"),
            "d": ("Examine the picture.", "livingroom_picture"),
            "e": ("Examine the fireplace.", "livingroom_fireplace"),
            "f": ("Examine the bookshelf.", "livingroom_bookshelf"),
            "g": ("Go to the bedroom.", "bedroom"),
        },
    },
    "livingroom_door_leave": {
        "text": "You step away from the door.\n\nYou look around the living room again.",
        "image": "livingroom.png",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Examine the couches.", "livingroom_couches"),
            "b": ("Examine the front door.", "door"),
            "c": ("Light the oil lamp.", "livingroom_lamp"),
            "d": ("Examine the picture.", "livingroom_picture"),
            "e": ("Examine the fireplace.", "livingroom_fireplace"),
            "f": ("Examine the bookshelf.", "livingroom_bookshelf"),
            "g": ("Go to the bedroom.", "bedroom"),
        },
    },
    "door": {
        "text": "The door is secured with three separate obstacles: a combination lock, a padlock, and a wooden board.\nYou'll need to find a way to remove each one.",
        "image": "livingroom.png",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Enter the combination \"CtPW\".", "door_combo"),
            "b": ("Pry off the wooden board with the crowbar.", "door_board"),
            "c": ("Try the keys from the cellar on the padlock.", "door_padlock1"),
            "d": ("Try the key from the bedroom drawer on the padlock.", "door_padlock2"),
            "e": ("Step away from the door.", "livingroom_door_leave"),
        },
    },
    "door_combo": {
        "text": "You pull out the piece of paper you found in the bedroom and recheck the combination.\nYou enter \"CtPW\" into the combination lock. You hear a click as the lock opens.\nOne lock down, two more to go.\n\nYou look at the door again.",
        "image": "livingroom.png",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Enter the combination \"CtPW\".", "door_combo"),
            "b": ("Pry off the wooden board with the crowbar.", "door_board"),
            "c": ("Try the keys from the cellar on the padlock.", "door_padlock1"),
            "d": ("Try the key from the bedroom drawer on the padlock.", "door_padlock2"),
            "e": ("Step away from the door.", "livingroom_door_leave"),
        },
    },
    "door_board": {
        "text": "You take out the crowbar and position it against the wooden board securing the door. You apply pressure and begin prying it away from the frame.\nAfter a few attempts, the board finally comes loose and falls to the floor. You now have access to the remaining padlock.\n\nYou look at the door again.",
        "image": "livingroom.png",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Enter the combination \"CtPW\".", "door_combo"),
            "b": ("Pry off the wooden board with the crowbar.", "door_board"),
            "c": ("Try the keys from the cellar on the padlock.", "door_padlock1"),
            "d": ("Try the key from the bedroom drawer on the padlock.", "door_padlock2"),
            "e": ("Step away from the door.", "livingroom_door_leave"),
        },
    },
    "door_padlock1": {
        "text": "You examine the remaining padlock. It looks similar to the one securing the cellar trapdoor, but the keys you found earlier don't appear to fit.\nYou'll need to find another way to open it. Maybe the bedroom has what you need.\n\nYou look at the door again.",
        "image": "livingroom.png",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Enter the combination \"CtPW\".", "door_combo"),
            "b": ("Pry off the wooden board with the crowbar.", "door_board"),
            "c": ("Try the keys from the cellar on the padlock.", "door_padlock1"),
            "d": ("Try the key from the bedroom drawer on the padlock.", "door_padlock2"),
            "e": ("Step away from the door.", "livingroom_door_leave"),
        },
    },
    "door_padlock2": {
        "text": "You try the new key on the padlock.. You take a deep breath before turning it, but an overwhelming feeling of dread fills you.\nIt's not the key..",
        "image": "livingroom.png",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Check the bedroom for clues.", "bedroom"),
            "b": ("Check the living room for clues.", "livingroom"),
            "c": ("Go back down to the basement.", "finale"),
        },
    },

# PHASE 4 =================

    
    "bedroom": {
        "text": "5bedroom.txt",
        "image": "bedroom.png",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Examine the bed.", "bedroom_bed"),
            "b": ("Examine the empty beer bottles.", "bedroom_bottles"),
            "c": ("Examine the loose floorboard.", "floorboard"),
            "d": ("Open the left drawer.", "bedroom_drawer_left"),
            "e": ("Open the right drawer.", "drawer_right"),
            "f": ("Go back to the living room.", "livingroom"),
        },
    },
    "bedroom_bed": {
        "text": "You look over the dirty sheets but don't find anything useful.\n\nYou turn away and look around the bedroom again.",
        "image": "bedroom.png",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Examine the bed.", "bedroom_bed"),
            "b": ("Examine the empty beer bottles.", "bedroom_bottles"),
            "c": ("Examine the loose floorboard.", "floorboard"),
            "d": ("Open the left drawer.", "bedroom_drawer_left"),
            "e": ("Open the right drawer.", "drawer_right"),
            "f": ("Go back to the living room.", "livingroom"),
        },
    },
    "bedroom_bottles": {
        "text": "You pick up one of the bottles. It smells strongly of alcohol, but it's empty.\n\nYou turn away and look around the bedroom again.",
        "image": "bedroom.png",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Examine the bed.", "bedroom_bed"),
            "b": ("Examine the empty beer bottles.", "bedroom_bottles"),
            "c": ("Examine the loose floorboard.", "floorboard"),
            "d": ("Open the left drawer.", "bedroom_drawer_left"),
            "e": ("Open the right drawer.", "drawer_right"),
            "f": ("Go back to the living room.", "livingroom"),
        },
    },
    "floorboard": {
        "text": "You notice that one of the floorboards moves slightly when you step on it.\nYou aren't sure what's underneath.",
        "image": "bedroom.png",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Lift the floorboard.", "death_floor"),
            "b": ("Leave it alone.", "bedroom_floorboard_leave"),
        },
    },
    "bedroom_floorboard_leave": {
        "text": "You decide to leave the floorboard alone.\n\nYou look around the bedroom again.",
        "image": "bedroom.png",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Examine the bed.", "bedroom_bed"),
            "b": ("Examine the empty beer bottles.", "bedroom_bottles"),
            "c": ("Examine the loose floorboard.", "floorboard"),
            "d": ("Open the left drawer.", "bedroom_drawer_left"),
            "e": ("Open the right drawer.", "drawer_right"),
            "f": ("Go back to the living room.", "livingroom"),
        },
    },
    "death_floor": {
        "text": "TXT_death_floor.txt",
        "image": "death.png",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Play again", "start"),
        },
    },
    "bedroom_drawer_left": {
        "text": "As you slowly pull the drawer open, a spider suddenly jumps out at you! Startled, you pull your hand back.\nAfter recovering from the scare, you look inside and find a pack of cigarettes.\n\nYou turn away and look around the bedroom again.",
        "image": "bedroom.png",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Examine the bed.", "bedroom_bed"),
            "b": ("Examine the empty beer bottles.", "bedroom_bottles"),
            "c": ("Examine the loose floorboard.", "floorboard"),
            "d": ("Open the left drawer.", "bedroom_drawer_left"),
            "e": ("Open the right drawer.", "drawer_right"),
            "f": ("Go back to the living room.", "livingroom"),
        },
    },
    "drawer_right": {
        "text": "You open the drawer and find a key and a small piece of paper with a combination written on it: \"CtPW.\"",
        "image": "bedroom.png",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Examine the piece of paper.", "bedroom_paper"),
            "b": ("Close the drawer.", "bedroom_drawer_right_leave"),
        },
    },
    "bedroom_paper": {
        "text": "You carefully inspect the piece of paper. The combination appears to be written in an unusual format, but it may be important.\nYou decide to hold onto it in case you find somewhere to use it. You remember seeing a combination lock on the front door. Perhaps this is what it belongs to.\n\nYou put the paper away and look around the bedroom again.",
        "image": "bedroom.png",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Examine the bed.", "bedroom_bed"),
            "b": ("Examine the empty beer bottles.", "bedroom_bottles"),
            "c": ("Examine the loose floorboard.", "floorboard"),
            "d": ("Open the left drawer.", "bedroom_drawer_left"),
            "e": ("Open the right drawer.", "drawer_right"),
            "f": ("Go back to the living room.", "livingroom"),
        },
    },
    "bedroom_drawer_right_leave": {
        "text": "You close the drawer.\n\nYou look around the bedroom again.",
        "image": "bedroom.png",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Examine the bed.", "bedroom_bed"),
            "b": ("Examine the empty beer bottles.", "bedroom_bottles"),
            "c": ("Examine the loose floorboard.", "floorboard"),
            "d": ("Open the left drawer.", "bedroom_drawer_left"),
            "e": ("Open the right drawer.", "drawer_right"),
            "f": ("Go back to the living room.", "livingroom"),
        },
    },

# Finish =====================

    
    "finale": {
        "text": "finale.txt",
        "image": "final.png",
        "music": "",
        "sfx": "",
        "choices":{
            "a": ("Play again", "start"),
        },
    },
}