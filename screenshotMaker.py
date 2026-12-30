from PIL import Image
import time
import mss

with mss.mss() as sct:
    screenshotParam = {
        "top": 200,
        "left": 200,
        "width": 100,
        "height": 100,
    }

    screenshotParam = sct.monitors[1] #full screen for tests

    def makeScreenShot(nrOfScreenshot):
        shot = sct.grab(screenshotParam)
        img = Image.frombytes("RGB",shot.size,shot.bgra,"raw","BGRX")
        img.save("frame_{nrOfScreenshoot}.png")

    makeScreenShot(1)