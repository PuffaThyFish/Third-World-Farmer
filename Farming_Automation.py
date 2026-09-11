from TWF_API import TWF_API
import time

class JohnFarmer:
    def __init__(self, coordsFolder, gameRegion):
        self.api = TWF_API(coordsFolder, gameRegion)

    def tierOneAutomation(self):
        print('the third world shall tremble')
        while True:
            self.api.openMenus()
            print('planting corn')
            for i in range(18):
                self.api.plantCrop('corn', i)
            print('placing chickens')
            for i in range(8):
                self.api.placeAnimal('chicken', i)
            self.api.passYear()


farmer = JohnFarmer("coords/laptop", (480, 440, 2000, 1040), (2080, 458, 99, 30), (593, 461, 391, 26))
print('the farmer awakes...')
time.sleep(3)
farmer.tierOneAutomation()