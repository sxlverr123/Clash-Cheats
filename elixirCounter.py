import time
import math
import threading
from fractions import Fraction
from screenGrabber import capture_frame, troops_from_frame, init_computerVision
import json



enemyTroops = ["EHog", "EMusk", "EGolem", "ESkeleton", "ELog", "ESpirit", "EFireball", "ECannon"]

troopDict = {
    "EHog": Fraction(4, 1),
    "ECannon": Fraction(3, 1),
    "ESkeleton": Fraction(1, 3),
    "ESpirit": Fraction(1, 1),
    "ELog": Fraction(2, 1),
    "EIceGolem": Fraction(2, 1),
    "EMusk": Fraction(4, 1),
    "EFireball": Fraction(4, 1),
}


def filter_troops(troops):
    out = []
    for item in troops:
        if item["troop"] in enemyTroops:
            out.append(item["troop"])
    return out

generation = 2.8
elixir = Fraction(7, 1)
MAX_ELIXIR = Fraction(10, 1)
start = time.time()

elixir_lock = threading.Lock()


def increase():
    global elixir
    while True:
        if elixir < MAX_ELIXIR:
            elixir_rate = math.floor((time.time() - start) / 120) + 1
            time.sleep(generation / elixir_rate)
            with elixir_lock:
                elixir = min(MAX_ELIXIR, elixir + Fraction(1, 1))
                write_elixir_state()
            #print(f"Elixir: {int(elixir)}")
        else:
            time.sleep(0.1)


def decrease():
    global elixir
    init_computerVision()
    prevState = set()
    while True:
        frame = capture_frame()
        troops = troops_from_frame(frame)
        troops = filter_troops(troops)

        current_set = set(troops)
        newTroops = [t for t in current_set if t not in prevState]

        for troop in newTroops:
            elixir_cost = troopDict.get(troop, Fraction(0, 1))
            with elixir_lock:
                elixir = max(Fraction(0, 1), elixir - elixir_cost)
        if newTroops:
            write_elixir_state(new_troops=list(newTroops))
        prevState = current_set
        time.sleep(0.5)


def write_elixir_state(new_troops=None):
    state = {
        "elixir": float(elixir),  
        "elixir_exact": str(elixir), 
        "timestamp": time.time()
    }
    if new_troops:
        state["new_troops"] = new_troops
        state["new_troops_ts"] = time.time()

    with open(r"C:\Temp\clash_state.json", "w") as f:
        json.dump(state, f)