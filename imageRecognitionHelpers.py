import keyboard
import pyautogui as pag  
import time 


def findImage(filepath, region):
    print('starting listener, press f to find image')
    while True:
        if keyboard.is_pressed('f'): # f for find
            try: 
                coords = pag.locateCenterOnScreen(filepath, region=region)    
                print(f'found at: {coords}')
            except:
                print('failed to find')
            time.sleep(0.2) # prevent repeated inputs from 1 press

def regionOutliner(region): # region ranges must be multiples of 10
    pag.FAILSAFE = False
    xCur, yCur, xRange, yRange = region
    print('starting region outliner')
    time.sleep(3)
    pag.moveTo(xCur, yCur)
    print(f"top left corner at {xCur, yCur}")
    for i in range(xRange//10):
        xCur += 10
        pag.moveTo(xCur, yCur)
    print(f"top right corner at {xCur, yCur}")
    for i in range(yRange//10):
        yCur += 10
        pag.moveTo(xCur, yCur)
    print(f"bottom right corner at {xCur, yCur}")
    for i in range(xRange//10):
        xCur -= 10
        pag.moveTo(xCur, yCur)
    print(f"bottom left corner at {xCur, yCur}")
    for i in range(yRange//10):
        yCur -= 10
        pag.moveTo(xCur, yCur)
    print(f"back to top left corner at {xCur, yCur}")
    pag.FAILSAFE = True

regionOutliner((480, 440, 2000, 1040))
#findImage("images/tidbits/calendar.png", (480, 440, 2000, 1040))