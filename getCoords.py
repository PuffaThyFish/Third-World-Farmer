import pynput as pyin

class coordClicker:
    def __init__(self, coordFilePath, coordName, coordNum):
        self.clickCounter = 0
        self.coordFile = coordFilePath
        self.coordName = coordName
        self.coordNum = coordNum
        self.done = False

    def getCoords(self):
        print(f"Hello, please click on the center of each {self.coordName}, right click to cancel")
        with pyin.mouse.Listener(on_click = self.recordCoords) as listener:
            listener.join()

    def recordCoords(self, x, y, button, pressed):
        if pressed and button == pyin.mouse.Button.left:
            with open(self.coordFile, 'a') as file:
                file.write(f'{x}, {y} \n')
            self.clickCounter += 1
            print(f'Click recorded for coord {self.clickCounter} at: {x}, {y}')
            if self.clickCounter == self.coordNum:
                print(f'All {self.coordName} coords recorded.')
                return 50/0
        elif button == pyin.mouse.Button.right:
            print('Program terminated.')
            return 50/0

def getCoords():
    farm = coordClicker('coords/laptop/farmCoords.txt', 'farm', 18)
    farm.getCoords()

getCoords()