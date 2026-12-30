from PIL import Image
import time
import mss
import easyocr
import numpy as np

reader = easyocr.Reader(["en"], gpu=True)

with mss.MSS() as sct:
    screenshotParam = {
        "top": 400,
        "left": 1536,
        "width": 230,
        "height": 50,
    } #use yours!

    def makeScreenShot(nrOfScreenshot):
        shot = sct.grab(screenshotParam)
        img = Image.frombytes("RGB",shot.size,shot.bgra,"raw","BGRX")
        img.save(f"frame_{nrOfScreenshot}.png")
        checkSpeed(img,nrOfScreenshot)

    def screenEveryOneSecond():
        i = 0
        while(True):
            makeScreenShot(i)
            i+= 1
            time.sleep(1)

    def checkSpeed(img,frame):
        result = reader.readtext(np.array(img),allowlist="0123456789",detail=0) #np.arrey converts image to array numpy for model
        if result and result[0].isdigit():
            print(int(result[0]))
            print("frame: ")
            print(frame)
            print("-------")

    screenEveryOneSecond()
