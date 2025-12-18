import time
import threading
import mss
import cv2
import numpy as np
from inference_sdk import InferenceHTTPClient
import tempfile
import os
import json
from cardCycle import cardUpdater, getHand


enemyTroops = ["EHog", "EMusk", "EGolem", "ESkeleton", "ELog", "ESpirit", "EFireball"]

current_elixir = 10
last_elixir_update_time = time.time()
game_started = False
match_start_time = time.time()
elixir_spent = 0

elixir_costs = {
    "HogRider": 4,
    "Cannon": 3,
    "Skeletons": 1,
    "IceSpirit": 1,
    "Log": 2,
    "IceGolem": 2,
    "Muskateer": 4,
    "Fireball": 4,
}

capture_region = {
    "top": 407,
    "left": 1469,
    "width": 448,
    "height": 591,
}

client = InferenceHTTPClient(
    api_url="https://serverless.roboflow.com",
    api_key="Uoo3lejuM39FjoU4Lqiq"
)
def init_computerVision():
    return InferenceHTTPClient(
        api_url="https://serverless.roboflow.com",
        api_key="Uoo3lejuM39FjoU4Lqiq"
    )

def capture_frame():
    with mss.mss() as sct:
        scr = sct.grab(capture_region)
    frame = np.array(scr)
    return cv2.cvtColor(frame, cv2.COLOR_BGRA2BGR)


def save_first_frame():
    frame = capture_frame()
    output_path = os.path.join('images', 'first_frame.png')
    os.makedirs('images', exist_ok=True)
    cv2.imwrite(output_path, frame)
    print(f"First frame saved to {output_path}")
    return output_path


def troops_from_frame(frame):
    with tempfile.NamedTemporaryFile(suffix=".jpg", delete=False) as tmp:
        cv2.imwrite(tmp.name, frame)
        img_path = tmp.name

    try:
        result = client.run_workflow(
            workspace_name="emekas-workspace",
            workflow_id="detect-count-and-visualize-5",
            images={"image": img_path},
            use_cache=True
        )

        predictions = result[0]["predictions"]["predictions"]
        troops = []
        for p in predictions:
            troops.append({
                "troop": p["class"],
                "x": int(p["x"]),
                "y": int(p["y"]),
            })

        troop_names = [t["troop"] for t in troops]

        state_path = r"C:\Temp\clash_state.json"
        try:
            if os.path.exists(state_path):
                with open(state_path, "r", encoding="utf-8") as f:
                    state = json.load(f)
            else:
                state = {}
        except:
            state = {}

        state["new_troops"] = troop_names
        state["new_troops_ts"] = int(time.time())


        with open(state_path, "w", encoding="utf-8") as f:
            json.dump(state, f, indent=2)

        return troops

    finally:
        try:
            os.unlink(img_path)
        except:
            pass
