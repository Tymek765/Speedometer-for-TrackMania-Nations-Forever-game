from PIL import Image
import time
import mss
import easyocr
import numpy as np
import math
from pathlib import Path
import eel #for combine js with py

MAX_SPEED = 400
MAX_SPEED_TO_SHOW = 400
MAX_SPEED_CHANGE_PER_SECOND = 100
PREFIX_FOR_SAVE_IMG = "frame_"
MAX_SPEED_ANALITIC_TIME_PER_SECOND = 4 #You could make it biger but in my opinion it is enough
SLOW_ALLOW = False
FILE_WITH_TEST_PATH = Path("config_file.txt")
TEST_IMG_COUNT = 31
ANGEL_COEFFICIENT = 180/MAX_SPEED_TO_SHOW

timeOfWaitingInSeconds = -1

reader = easyocr.Reader(["en"], gpu=True)
lastSpeed = -1

eel.init("web")
eel.start("index.html",block=False)

with mss.MSS() as sct:
    screenshotParam = { #FOR DEVELOPER(me xd)! SET IT FOR -1 AND ADD CHECK. (FOR CHECK IF USER SET HIS PARAMS)
        "top": 400,
        "left": 1536,
        "width": 230,
        "height": 50,
    } #use yours!


    def start():
        global timeOfWaitingInSeconds
        if not FILE_WITH_TEST_PATH.exists():
            wasItOk = testComputer(TEST_IMG_COUNT)
            if not wasItOk:
                print("Stop code! You should see reason up")
                return
        timeOfWaitingInSeconds = float(FILE_WITH_TEST_PATH.read_text(encoding="utf-8")) # I'm not using joson because I need only one variable to save and I'm prefere to use this if I can
        # I know after test I set this variable twice but I keep this because it makes my code easiest to read in the future (:
        if timeOfWaitingInSeconds <= 0 or timeOfWaitingInSeconds < 1/MAX_SPEED_ANALITIC_TIME_PER_SECOND: #Max seed... is variable in range 1-4 we divise one by this to have max time of break
            print("WORNING: Some thing went wrog try to delate file config_file.txt   code will not do it automaticly, because of security reasons.")
            return
        print(f"Set {1/timeOfWaitingInSeconds} analitic frames per second")
        screenEveryOneSecond()

    def makeScreenShot(nrOfScreenshot):
        shot = sct.grab(screenshotParam)
        img = Image.frombytes("RGB",shot.size,shot.bgra,"raw","BGRX")
        print(img)
        #img.save(f"frame_{nrOfScreenshot}.png")  #un comment this line only for debug
        return checkSpeed(img,nrOfScreenshot)

    @eel.expose 
    def screenEveryOneSecond():
        i = 0
        while True:
            start = time.perf_counter()
            speed = makeScreenShot(i)
            angle = calculateAngle(speed) #if False it will return False too
            eel.setAngle(angle,speed)
            print(f"Angle: {angle}")
            i+= 1
            time.sleep(max(0,timeOfWaitingInSeconds-(time.perf_counter() - start)))

    def checkSpeed(img,frame):
        global lastSpeed   #code will use lastSpeed variable in this fn (not create new variable just for fn)
        result = reader.readtext(np.array(img),allowlist="0123456789",detail=0) #np.array converts image to array numpy for model 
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
        global lastSpeed
        imgs = []
        for i in range(test_img_count): #load all images. To check only model speed.
            with Image.open(f"screensToConfig/{PREFIX_FOR_SAVE_IMG}{i}.png") as img:
                imgs.append(np.array(img.convert("RGB"))) #convert to numberpy table to have acces for this file in next steps
            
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
               return False
            timeOfWaitingInSeconds = timeForOneImg #very important line. When user has slow computer math flor from 1/timeF... could be 0  and the we try to divaid by this.
        else:
            timeOfWaitingInSeconds = 1/nr_of_analitic_img_per_second
        print("Test ended -----------------------")
        print(f"Your computer could analitic img in: {timeForOneImg} seconds.")
        FILE_WITH_TEST_PATH.write_text(str(timeOfWaitingInSeconds),encoding="utf-8")
        real_fps = 1/timeOfWaitingInSeconds
        print(f"Set fps to {real_fps } analitic frames per second. Great if you have bettwen 4 and 1")
        lastSpeed = -1
        return True

    def calculateAngle(speed):
        if speed == False:
            return
        return speed * ANGEL_COEFFICIENT

    start()