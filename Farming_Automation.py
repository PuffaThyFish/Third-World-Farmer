from TWF_API import TWF_API
import time

class JohnFarmer:
    def __init__(self, coordsFolder, gameRegion):
        self.api = TWF_API(coordsFolder, gameRegion)

    def tierOneAutomation(self):
        print('farming like a chud')
        while True:
            self.api.openMenus()
            print('planting corn')
            for i in range(18):
                self.api.plantCrop('corn', i)
            print('placing chickens')
            for i in range(8):
                self.api.placeAnimal('chicken', i)
            self.api.passYear()


farmer = JohnFarmer("coords/laptop", (480, 440, 2000, 1040))
time.sleep(3)
