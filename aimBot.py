from pynput import keyboard
import mss
import cv2
import numpy as np
import pyautogui
import os
import time

cardSlots = [1551, 1647, 1752, 1851]  
cardSize = [1080, 100, 120]  

CARD_SLOTS = [
    {"top": cardSize[0], "left": x, "width": cardSize[1], "height": cardSize[2]}
    for x in cardSlots
]

LEFT_PLACEMENT = (1680, 809)   
RIGHT_PLACEMENT = (1705, 809)  

CANNON_TEMPLATE = "cardArt/Cannon.png" 

MATCH_THRESHOLD = 0.28



def capture_card_slots():
    screenshots = []
    with mss.mss() as sct:
        for slot in CARD_SLOTS:
            img = sct.grab(slot)
            frame = np.array(img)
            frame = cv2.cvtColor(frame, cv2.COLOR_BGRA2BGR)
            screenshots.append(frame)
    return screenshots


def load_template(template_path):
    if not os.path.exists(template_path):
        print(f"Template not found: {template_path}")
        return None
    
    template = cv2.imread(template_path)
    if template is None:
        print(f"Failed to load template: {template_path}")
        return None
    
    return template


def find_card_in_slots(screenshots, template):
    if template is None:
        return None
    
    best_match_val = 0
    best_slot = None
    
    for idx, screenshot in enumerate(screenshots):
        if screenshot.shape[:2] != template.shape[:2]:
            template_resized = cv2.resize(template, (screenshot.shape[1], screenshot.shape[0]))
        else:
            template_resized = template
        
        result = cv2.matchTemplate(screenshot, template_resized, cv2.TM_CCOEFF_NORMED)
        min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)
        
        if max_val > best_match_val:
            best_match_val = max_val
            best_slot = idx
    
    if best_match_val >= MATCH_THRESHOLD:
        print(f"Card found in slot {best_slot} (confidence: {best_match_val:.2f})")
        return best_slot
    else:
        print(f"Card not found (best match: {best_match_val:.2f})")
        return None


def click_card_and_place(slot_index, placement_coords):
    slot = CARD_SLOTS[slot_index]
    card_x = slot["left"] + slot["width"] // 2
    card_y = slot["top"] + slot["height"] // 2
    
    pyautogui.click(card_x, card_y)
    time.sleep(0.05) 
    
    pyautogui.click(placement_coords[0], placement_coords[1])
    print(f"Placed card from slot {slot_index} at {placement_coords}")


def find_and_place_cannon(placement_coords):
    template = load_template(CANNON_TEMPLATE)
    if template is None:
        return
    
    screenshots = capture_card_slots()
    
    slot_index = find_card_in_slots(screenshots, template)
    
    if slot_index is not None:
        click_card_and_place(slot_index, placement_coords)
    else:
        print("Cannon not in hand")


def on_press(key):
    try:
        if key == keyboard.Key.left:
            print("Left arrow pressed - placing cannon left")
            find_and_place_cannon(LEFT_PLACEMENT)
        elif key == keyboard.Key.right:
            print("Right arrow pressed - placing cannon right")
            find_and_place_cannon(RIGHT_PLACEMENT)
    except Exception as e:
        print(f"Error in aim bot: {e}")


def aimBot():
    print("Aim bot started - press left/right arrow keys to place cannon")
    
    listener = keyboard.Listener(on_press=on_press)
    listener.start()
    listener.join() 

if __name__ == "__main__":
    aimBot()

