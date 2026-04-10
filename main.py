from flask import Flask, request, jsonify
import pyautogui as pg
import time
import sys

app = Flask(__name__)

def AutoMation(word):
    word = word.lower()

    if word == "/exit" or word == "/bye":
        sys.exit(0)
    
    elif word == "vs code": 
        pg.moveTo(371, 742, duration=2)
        pg.click()
        time.sleep(2)
        pg.write("Vs code", interval=0.06)
        time.sleep(3)
        pg.moveTo(723, 379, duration=2)
        pg.click()
        
    elif word == "github":
        pg.moveTo(725, 740, duration=2)
        pg.click()
        time.sleep(4)
        pg.moveTo(645, 150, duration=2)
        pg.click()
        pg.write("Github", interval=0.05)
        pg.press("enter")
        time.sleep(2)
        pg.moveTo(484, 500, duration=2)
        pg.click()
        
    elif word == "linkden":
        pg.moveTo(725, 740, duration=2)
        pg.click()
        time.sleep(4)
        pg.moveTo(645, 150, duration=2)
        pg.click()
        pg.write("linkden", interval=0.05)
        pg.press("enter")
        time.sleep(2)
        pg.moveTo(217, 383, duration=2)
        pg.click()

    elif word == "cursor":
        pg.moveTo(371, 742, duration=2)
        pg.click()
        time.sleep(2)
        pg.write("cursor", interval=0.06)
        time.sleep(3)
        pg.moveTo(723, 379, duration=2)
        pg.click()

    elif word == "instagram":
        pg.moveTo(725, 740, duration=2)
        pg.click()
        time.sleep(4)
        pg.moveTo(645, 150, duration=2)
        pg.click()
        pg.write("Instagram", interval=0.05)
        pg.press("enter")
        time.sleep(2)
        pg.moveTo(215, 443, duration=2)
        pg.click()
        
    else:
        pg.moveTo(725, 740, duration=2)
        pg.click()
        time.sleep(4)
        pg.moveTo(645, 150, duration=2)
        pg.click()
        pg.write(word)
        pg.press("enter")
        

@app.route("/run", methods=["POST"])
def run():
    data = request.json
    word = data.get("query")

    print("FUNCTION CALLED:", word)   # debug

    AutoMation(word)

    return jsonify({"status": "done"})

if __name__ == "__main__":
    app.run(debug=True)