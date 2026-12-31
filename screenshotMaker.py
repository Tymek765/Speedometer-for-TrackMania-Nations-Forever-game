from PIL import Image
import time
import mss
import easyocr
import numpy as np

MAX_SPEED = 1000
MAX_SPEED_CHANGE_PER_SECOND = 100


reader = easyocr.Reader(["en"], gpu=True)
lastSpeed = 0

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
            print(f"Frame: {frame} speed { int(result[0])}") #WORNING: This model don't works perfect! You need to check is that speed in range
            lastSpeed = int(result[0])
            speed = int(result[0])
            if speed > MAX_SPEED:
                print(f"To high (>{MAX_SPEED}). speed: {speed}")
                return False
            elif abs(lastSpeed - speed) >= MAX_SPEED_CHANGE_PER_SECOND:
                print(f"To high change of speed(change>{MAX_SPEED_CHANGE_PER_SECOND}). Change: {abs(lastSpeed - speed)}")
                return False
            #Limits are high and I done this on purpuse. This is just for prevent crazy results.
            #speed is probobly correct there.
            return speed
        else:
            print("No number")
            return False

    def testComputer():
        for i in range(31):
            pass
            #to be continiu
    screenEveryOneSecond()
