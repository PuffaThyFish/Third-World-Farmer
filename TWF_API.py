import keyboard
import pyautogui as pag
from pyautogui import ImageNotFoundException
import time
from screenReading import readMoneyFromImage, readPricesFromImage

class TWF_API:
    def __init__(self, coordsFolder, gameRegion, moneyRegion, cropPricesRegion):
        self.gameRegion = gameRegion
        self.topGameRegion = (gameRegion[0], gameRegion[1], gameRegion[2], gameRegion[3]//2)
        self.leftGameRegion = (gameRegion[0], gameRegion[1], gameRegion[2]//3, gameRegion[3])
        self.moneyRegion = moneyRegion
        self.cropPricesRegion = cropPricesRegion
        self.coords = dict()
        self.initCoords(coordsFolder)
        self.selected = None
        self.farmStatus = {"farm": [None]*18, "farmUpgrade": [None]*4, "animal": [None]*8, "animalUpgrade": [None]*7,
                           "menus": [None]*5, "upgrades": [False]*6}
        self.currentYear = 0
        self.currentMoney = 0
        self.cropPrices = {"corn": None, "wheat": None, "cotton": None, "peanuts": None}

    def initCoords(self, coordFileFolder):
        with open(f'{coordFileFolder}/animalCoords.txt', 'r') as file:
            self.coords['animalCoords'] = [tuple(map(int, line.strip().split(','))) for line in file.readlines()]
        with open(f'{coordFileFolder}/animalUpgradeCoords.txt', 'r') as file:
            self.coords['animalUpgradeCoords'] = [tuple(map(int, line.strip().split(','))) for line in file.readlines()]
        with open(f'{coordFileFolder}/cropCoords.txt', 'r') as file:
            self.coords['cropCoords'] = [tuple(map(int, line.strip().split(','))) for line in file.readlines()]
        with open(f'{coordFileFolder}/cropUpgradeCoords.txt', 'r') as file:
            self.coords['cropUpgradeCoords'] = [tuple(map(int, line.strip().split(','))) for line in file.readlines()]
        with open(f'{coordFileFolder}/endTurnCoords.txt', 'r') as file:
            self.coords['endTurnCoords'] = [tuple(map(int, line.strip().split(','))) for line in file.readlines()]
        with open(f'{coordFileFolder}/farmPlotCoords.txt', 'r') as file:
            self.coords['farmPlotCoords'] = [tuple(map(int, line.strip().split(','))) for line in file.readlines()]
        with open(f'{coordFileFolder}/farmUpgradeCoords.txt', 'r') as file:
            self.coords['farmUpgradeCoords'] = [tuple(map(int, line.strip().split(','))) for line in file.readlines()]
        with open(f'{coordFileFolder}/livestockCoords.txt', 'r') as file:
            self.coords['livestockCoords'] = [tuple(map(int, line.strip().split(','))) for line in file.readlines()]
        with open(f'{coordFileFolder}/livestockUpgradeCoords.txt', 'r') as file:
            self.coords['livestockUpgradeCoords'] = [tuple(map(int, line.strip().split(','))) for line in file.readlines()]
        with open(f'{coordFileFolder}/mainUpgradeCoords.txt', 'r') as file:
            self.coords['mainUpgradeCoords'] = [tuple(map(int, line.strip().split(','))) for line in file.readlines()]
        with open(f'{coordFileFolder}/menuCoords.txt', 'r') as file:
            self.coords['menuCoords'] = [tuple(map(int, line.strip().split(','))) for line in file.readlines()]

    def readTextValues(self):
        self.currentMoney = self.getMoney()
        cornPrice, wheatPrice, cottonPrice, peanutPrice = self.getCropPrices()

    def getMoney(self):
        currentMoneyImage = pag.screenshot(region=self.moneyRegion)
        currentMoney = readMoneyFromImage(currentMoneyImage)
        print(f"current money: ${currentMoney}")
        return currentMoney

    def getCropPrices(self):
        cropPricesImage = pag.screenshot(region=self.cropPricesRegion)
        prices = readPricesFromImage(cropPricesImage)
        return prices

    def openMenus(self):
        for coord in self.coords['menuCoords']:
            pag.click(coord)
            time.sleep(0.3)

    def plantCrop(self, cropType, plotNum):
        if self.selected != cropType:
            self.selectCrop(cropType)
        pag.moveTo(self.coords['farmPlotCoords'][plotNum])
        pag.click()
        self.farmStatus['farm'][plotNum] = cropType
        time.sleep(0.2)

    def selectCrop(self, cropType):
        cropCoords = {
            "corn": self.coords['cropCoords'][0],
            "wheat": self.coords['cropCoords'][1],
            "cotton": self.coords['cropCoords'][2],
            "peanut": self.coords['cropCoords'][3]
            }
        pag.click(cropCoords[cropType])
        time.sleep(0.4)
        self.selected = cropType

    def placeAnimal(self, animalType, plotNum):
        if self.selected != animalType:
            self.selectAnimal(animalType)
        pag.click(self.coords['animalCoords'][plotNum])
        self.farmStatus['animal'][plotNum] = animalType
        time.sleep(0.2)

    def selectAnimal(self, animalType):
        animalCoords = {
            "chicken": self.coords['animalCoords'][0],
            "pig": self.coords['animalCoords'][1],
            "cattle": self.coords['animalCoords'][2],
            "elephant": self.coords['animalCoords'][3],
            }
        pag.click(animalCoords[animalType])
        time.sleep(0.3)
        self.selected = animalType

    def placeFarmUpgrade(self, upgradeType, plotNum):
        if self.selected != upgradeType:
            self.selectFarmUpgrade(upgradeType)
        pag.click(self.coords['farmUpgradeCoords'][plotNum])
        self.farmStatus['farmUpgrade'][plotNum] = upgradeType
        time.sleep(0.2)

    def selectFarmUpgrade(self, upgradeType):
        farmUpgradeCoords = {
            "shovel": self.coords['farmUpgradeCoords'][0],
            "scythe": self.coords['farmUpgradeCoords'][1],
            "plow": self.coords['farmUpgradeCoords'][2],
            "tractor": self.coords['farmUpgradeCoords'][3],
            "harvester": self.coords['farmUpgradeCoords'][4]
            }
        pag.click(farmUpgradeCoords[upgradeType])
        time.sleep(0.3)
        self.selected = upgradeType

    def placeAnimalUpgrade(self, upgradeType, plotNum):
        if self.selected != upgradeType:
            self.selectAnimalUpgrade(upgradeType)
        pag.click(self.coords['animalUpgradeCoords'][plotNum])
        self.farmStatus['animalUpgrade'][plotNum] = upgradeType
        time.sleep(0.2)

    def selectAnimalUpgrade(self, upgradeType):
        animalUpgradeCoords = {
            "shed": self.coords['animalUpgradeCoords'][0],
            "well": self.coords['animalUpgradeCoords'][1],
            "barn": self.coords['animalUpgradeCoords'][2],
            }
        pag.click(animalUpgradeCoords[upgradeType])
        time.sleep(0.3)
        self.selected = upgradeType

    def buyMainUpgrade(self, upgradeType):
        mainUpgradeCoords = {
            "cellphone": self.coords['mainUpgradeCoords'][1],
            "road": self.coords['mainUpgradeCoords'][2],
            "school": self.coords['mainUpgradeCoords'][3],
            "hospital": self.coords['mainUpgradeCoords'][4],
            "representative": self.coords['mainUpgradeCoords'][5],
            "insurance": self.coords['mainUpgradeCoords'][6],
            }
        pag.click(mainUpgradeCoords[upgradeType])
        time.sleep(0.3)
        pag.click(mainUpgradeCoords[0]) # buy button is in a fixed spot
        time.sleep(0.3)  
        self.farmStatus['upgrades'][list(mainUpgradeCoords.keys()).index(upgradeType)] = True

    def resetFarmStatus(self):
        self.farmStatus['farm'] = [None]*18

    def passYear(self):
        # previously, clicks would occasionally miss, throwing off the game loop
        # to avoid this, pass year will continually run until confirmation is found that each screen is progressed
        print('passing year')
        success = False
        while not success: # repeatedly try to click end turn
            pag.click(self.coords['endTurnCoords'][0])
            time.sleep(2.9) # wait for calendar animation to finish
            try: 
                pag.locateCenterOnScreen('images/tidbits/annual report.png', region=self.topGameRegion, grayscale=True, confidence=0.9)
                success = True
            except:
                print('failed to end year, trying again')
        success = False
        while not success: # repeat logic to get to start new turn
            pag.click(self.coords['endTurnCoords'][1])
            time.sleep(0.2) 
            try: 
                pag.locateCenterOnScreen('images/tidbits/crop2.png', region=self.leftGameRegion, grayscale=True, confidence=0.9)
                success = True
            except ImageNotFoundException: # while the click may have missed, this can also happen if the mercy popups appear, so try to find and click accept
                try: 
                    pag.locateCenterOnScreen('images/tidbits/popupbox.png', region=self.gameRegion, grayscale=True, confidence=0.9)
                    pag.click(self.coords['endTurnCoords'][2]) # click accept button
                    success = True
                    time.sleep(0.2)
                except ImageNotFoundException:
                    try: 
                        pag.locateCenterOnScreen('images/tidbits/gameOver.png', region=self.gameRegion, grayscale=True, confidence=0.9)
                        for i in range(20): print('--------------the farm has fallen--------------')
                        return 50/0
                    except ImageNotFoundException: print('failed to start new year, trying again') 
        self.resetFarmStatus()
        self.currentYear += 1
        print('-------year passed!-------')
        print(f'current year: {self.currentYear} \n')

class TWF_API_TESTER(TWF_API):
    def __init__(self, coordsFolder, gameRegion, moneyRegion, cropPricesRegion):
        super().__init__(coordsFolder, gameRegion, moneyRegion, cropPricesRegion)

    def main(self):
        print('entered debugging mode, press a hotkey to test function')
        while True:
            if keyboard.is_pressed('esc'): break
            elif keyboard.is_pressed('p'):
                self.passYear()
                time.sleep(0.2)
            elif keyboard.is_pressed('r'):
                self.readTextValues()



api = TWF_API_TESTER("coords/laptop", (480, 440, 2000, 1040), (2080, 458, 99, 30), (593, 461, 391, 26))
api.main()


