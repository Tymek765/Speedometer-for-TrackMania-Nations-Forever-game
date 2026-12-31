from PIL import Image
import time
import mss
import easyocr
import numpy as np
import math

MAX_SPEED = 1000
MAX_SPEED_CHANGE_PER_SECOND = 100
PREFIX_FOR_SAVE_IMG = "frame_"
MAX_SPEED_ANALITIC_TIME_PER_SECOND = 4 #You could make it biger but in my opinion it is enough
SLOW_ALLOW = False

timeOfWaitingInSeconds = -1

reader = easyocr.Reader(["en"], gpu=True)
lastSpeed = -1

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
        print(img)
        img.save(f"frame_{nrOfScreenshot}.png")
        checkSpeed(img,nrOfScreenshot)

    def screenEveryOneSecond():
        i = 0
        while(True):
            makeScreenShot(i)
            i+= 1
            time.sleep(timeOfWaitingInSeconds)

    def checkSpeed(img,frame):
        global lastSpeed   #code will use lastSpeed variable in this fn (not create new variable just for fn)
        result = reader.readtext(np.array(img),allowlist="0123456789",detail=0) #np.arrey converts image to array numpy for model 
        if result and result[0].isdigit():
            print(f"Frame: {frame} speed { int(result[0])}") #WORNING: This model don't works perfect! You need to check is that speed in range
            speed = int(result[0])
            if speed > MAX_SPEED:
                print(f"To high (>{MAX_SPEED}). speed: {speed}")
                lastSpeed = -1
                return False
            elif lastSpeed != -1 and abs(lastSpeed - speed) >= MAX_SPEED_CHANGE_PER_SECOND:
                print(f"To high change of speed(change>{MAX_SPEED_CHANGE_PER_SECOND}). Change: {abs(lastSpeed - speed)}")
                lastSpeed = -1
                return False
            lastSpeed = int(result[0])
            #Limits are high and I done this on purpuse. This is just for prevent crazy results.
            #speed is probobly correct there.
            return speed
        else:
            print("No number")
            return False

    def testComputer(test_img_count):
        global timeOfWaitingInSeconds
        imgs = []
        for i in range(test_img_count): #load all images. To check only model speed.
            imgs.append(Image.open(f"screensToConfig/{PREFIX_FOR_SAVE_IMG}{i}.png"))
        print(imgs)
        print("You have to start playing game. Test will strats in 5 second")
        time.sleep(5)
        print("Test started -----------------------")
        start = time.perf_counter() #start counting
        for i in range (test_img_count):
            checkSpeed(imgs[i],i)
        timeForOneImg = (time.perf_counter() - start)/test_img_count
        nr_of_analitic_img_per_second = math.floor(1/timeForOneImg)
        if(nr_of_analitic_img_per_second > MAX_SPEED_ANALITIC_TIME_PER_SECOND):
            nr_of_analitic_img_per_second = MAX_SPEED_ANALITIC_TIME_PER_SECOND
        if(nr_of_analitic_img_per_second<1):
            print("WARNING! YOUR COMPUTER IS SLOW SO THIS THING WILL NOT WORK WELL IN YOUR COMPUTER! IF IT IS NOT PROBLEM TO YOU SET VARIABLE 'SLOW_ALLOW' TO True")
            if not SLOW_ALLOW:
               return
        timeOfWaitingInSeconds = 1/nr_of_analitic_img_per_second
        print("Test ended -----------------------")
        print(f"Your computer could analitic img in: {timeForOneImg} seconds.")
        

    testComputer(31)