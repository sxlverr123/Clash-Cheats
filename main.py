from elixirCounter import increase, decrease
import threading
import time
from screenGrabber import save_first_frame
from cardCycle import cardUpdater
import subprocess
import sys
from aimBot import aimBot

def main():

   save_first_frame()

   state_server = subprocess.Popen([sys.executable, "state_server.py"], 
                                    stdout=subprocess.DEVNULL, 
                                    stderr=subprocess.DEVNULL)
   
   t_inc = threading.Thread(target=increase, daemon=True)
   t_dec = threading.Thread(target=decrease, daemon=True)
   t_cards = threading.Thread(target=cardUpdater, daemon=True)
   t_aim = threading.Thread(target=aimBot, daemon=True)
   
   t_aim.start()
   t_inc.start()
   t_dec.start()
   t_cards.start()

   try:
      # Keep main thread alive while daemon threads run
      while True:
         time.sleep(1)
   except KeyboardInterrupt:
      print("Stopping...")



if __name__ == "__main__":
   main()