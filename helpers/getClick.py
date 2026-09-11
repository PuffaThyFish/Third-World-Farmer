import pynput as pyin

def getClick():
    print("Please click on the desired location, right click to cancel")
    with pyin.mouse.Listener(on_click = recordClick) as listener:
        listener.join()

def recordClick(x, y, button, pressed):
    if button == pyin.mouse.Button.right: 
        return 50/0
    elif pressed == True: print(f"{x}, {y}")
    

getClick()