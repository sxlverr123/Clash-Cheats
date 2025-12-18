import json
import time
import os

cardStack = []
enemyTroops = ["EHog", "EMusk", "Egolem", "ESkeleton", "ESpirit", "EFireball", "ECannon", "OFireball", "OLog", "OGolem"]


STATE_PATH = r"C:\Temp\clash_state.json"


def writeHandToJSON(hand):

    try:
        if os.path.exists(STATE_PATH):
            with open(STATE_PATH, "r", encoding="utf-8") as f:
                state = json.load(f)
        else:
            state = {}
    except:
        state = {}

    state["hand"] = hand
    state["hand_ts"] = int(time.time())

    try:
        with open(STATE_PATH, "w", encoding="utf-8") as f:
            json.dump(state, f, indent=2)
    except Exception as e:
        print("Failed to write hand to state.data:", e)


def getHand():
    global cardStack
    if len(cardStack) == 8:
        return cardStack[:4]
    else:
        print(cardStack)
        return [""] * 4
    return hand

def filter_troops(troops):
    out = []
    for item in troops:
        if item["troop"] in enemyTroops:
            out.append(item["troop"])
    return out

def cardUpdater():
    from screenGrabber import capture_frame, troops_from_frame

    global cardStack

    while True:
        print("hand = " + str(getHand()))

        frame = capture_frame()

        troops = troops_from_frame(frame)
        troops = filter_troops(troops)

        for troop in troops:
            if troop not in cardStack and len(cardStack) < 8:
                cardStack.append(troop)
            elif troop in cardStack:
                cardStack.remove(troop)
                cardStack.append(troop)

        writeHandToJSON(getHand())
