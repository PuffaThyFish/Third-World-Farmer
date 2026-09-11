import pynput as pyin
from pynput import mouse

class RegionGetter:
    def __init__(self):
        self.firstClick = None
        self.secondClick = None
        self.listener = mouse.Listener(on_click=self.onClick)
        self.listener.start()
        self.stop = False
        print("region getter active")
        while not self.stop:
            pass

    def onClick(self, x, y, button, pressed):
        if pressed == True:
            if button == mouse.Button.left:
                print(f"click at {x}, {y}")
                if self.firstClick == None:
                    self.firstClick = (x, y)
                else:
                    self.secondClick = (x,y)
                    self.outputRegion()
                    self.firstClick = None
                    self.secondClick = None
            else: 
                self.listener.stop()
                self.stop = True

    def outputRegion(self):
        x1, y1 = self.firstClick
        x2, y2 = self.secondClick
        region = (x1, y1, x2-x1, y2-y1)
        print(f"Region: {region}")

regioninator = RegionGetter()