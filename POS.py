import mss
import cv2
import numpy as np
import os

cardSlots = [1551, 1647, 1752, 1851] 

cardSize = [1080, 100, 120]


def capture_card_slots():

    card_y = cardSize[0]  
    card_width = cardSize[1]
    card_height = cardSize[2] 
    
    os.makedirs('cardImages', exist_ok=True)
    
    with mss.mss() as sct:
        for i, x_pos in enumerate(cardSlots, 1):
            card_region = {
                "top": card_y,
                "left": x_pos,
                "width": card_width,
                "height": card_height,
            }
            
            screenshot = sct.grab(card_region)
            frame = np.array(screenshot)
            frame = cv2.cvtColor(frame, cv2.COLOR_BGRA2BGR)
            
            output_path = os.path.join('cardImages', f'card_slot_{i}.png')
            cv2.imwrite(output_path, frame)
            print(f"Card slot {i} saved to {output_path}")
    


if __name__ == "__main__":
    capture_card_slots()
