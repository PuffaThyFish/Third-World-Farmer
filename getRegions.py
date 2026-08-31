import pynput as pyin

class Region_Clicker:
    def __init__(self, coordFilePath, nextClicker=None):
        self.clickCounter = 0
        self.coordFile = coordFilePath
        self.nextClicker = nextClicker
        self.coordOne = None
        self.coordTwo = None
        self.canceled = False

    def getCoords(self):
        print(f"Hello, please click on the center of each {self.coordName}, right click to cancel")
        with pyin.mouse.Listener(on_click = self.recordCoords) as listener:
            listener.join()

        if not self.canceled and self.nextClicker != None:
            self.nextClicker.getCoords()
        elif not self.canceled:
            print('All coords recorded.')

    def recordCoords(self, x, y, button, pressed):
        if pressed and button == pyin.mouse.Button.left:
            with open(self.coordFile, 'a') as file:
                file.write(f'{x}, {y} \n')
            self.clickCounter += 1
            print(f'Click recorded for coord {self.clickCounter} at: {x}, {y}')
            if self.clickCounter == self.coordNum:
                print(f'All {self.coordName} coords recorded.')
                return False  
                
        elif button == pyin.mouse.Button.right:
            print('Program terminated.')
            self.canceled = True
            return False