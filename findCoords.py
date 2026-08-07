import pynput as pyin

def getCoords():
    with pyin.mouse.Listener(on_click = printCoord) as listener:
        listener.join()
        listener.start()

def printCoord(x, y, button, pressed, injected):
    if pressed == True and button == pyin.mouse.Button.left: 
        print(f'{x}, {y}')
        file = open('coords.txt', 'a')
        file.write(f'{x}, {y} \n')
        file.close
    elif button == pyin.mouse.Button.right: 
        file = open('coords.txt', 'a')
        file.write('\n\n')
        file.close
        return 50/0
    
    
getCoords()