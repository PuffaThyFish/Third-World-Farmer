import keyboard
import pyautogui as pag
import time
from screenReading import readTurnValues

class TWF_API:
    def __init__(self, coordsFolder, gameRegion):
        self.gameRegion = gameRegion
        self.coords = dict()
        self.initCoords(coordsFolder)
        self.farmStatus = {"farm": [0]*18, "farmUpgrade": [0]*4, "animal": [0]*8, "animalUpgrade": [0]*7,
                           "menus": [0]*5, }


    def initCoords(self, coordFileFolder):
        with open(f'{coordFileFolder}/farmCoords.txt', 'r') as file:
            self.coords['farmSpots'] = [tuple(map(int, line.strip().split(','))) for line in file.readlines()]
        with open(f'{coordFileFolder}/farmUpgradeCoords.txt', 'r') as file:
            self.coords['farmUpgrade'] = [tuple(map(int, line.strip().split(','))) for line in file.readlines()]
        with open(f'{coordFileFolder}/animalCoords.txt', 'r') as file:
            self.coords['animalSpots'] = [tuple(map(int, line.strip().split(','))) for line in file.readlines()]
        with open(f'{coordFileFolder}/animalUpgradeCoords.txt', 'r') as file:
            self.coords['animalUpgrade'] = [tuple(map(int, line.strip().split(','))) for line in file.readlines()]

    def readValues(self):

    def openMenus(self):
        for coord in self.coords['']

    def plantCrop(self, cropType, plotNum):
        selectCrop(cropType)
        pag.click(self.coords['farmSpots'][plotNum])

api = TWF_API("coords/laptop", (780, 490, 1000, 600))

def main():
    print('starting macro')
    while True:
        if keyboard.is_pressed('c'):
            plantCorn()
        elif keyboard.is_pressed('w'):
            plantWheat()
        elif keyboard.is_pressed('k'):
            plantCotton()
        elif keyboard.is_pressed('p'):
            plantPeanut()
        elif keyboard.is_pressed('1'):
            ThirdWorldFarmer()
        elif keyboard.is_pressed('3'):
            cornSpam()
        elif keyboard.is_pressed('y'):
            passYear()
        elif keyboard.is_pressed('o'):
            pag.click(1143, 801)
        elif keyboard.is_pressed('z'):
            break
        time.sleep(0.5)
    print('program ended')

def selectCrops():
    # make sure crop menu open
    try:
        pag.locateCenterOnScreen('images/corn.png', region=gameRegion)
    except: # either menu closed or we are poor
        try: pag.locateCenterOnScreen('images/noCorn.png', region=gameRegion)
        except: # menu closed so open it
            menuCoords = pag.locateCenterOnScreen('images/crops.png', region=gameRegion) 
            pag.click(menuCoords) # click crop menu
            time.sleep(1)

def selectUpgrades():
    # make sure upgrade menu open
    try:
        pag.locateCenterOnScreen('images/phone.png', region=gameRegion)
    except: # either menu closed or we are poor
        try: pag.locateCenterOnScreen('images/noPhone.png', region=gameRegion)
        except: # menu closed so open it
            menuCoords = pag.locateCenterOnScreen('images/upgrades.png', region=gameRegion) 
            pag.click(menuCoords) # click upgrades menu
            time.sleep(1)
 
def plantCorn():
    print('CORRRRN')
    # open crop menu
    selectCrops()
    # select corn icon
    try:
        plantCoords = list(pag.locateAllOnScreen('images/corn.png', region=gameRegion))
        if  len(plantCoords) == 1: # crop not already selected
            pag.click(plantCoords[0][0:2])
        plantCrop()
    except: # cant afford 
        print('POOR') 
        
def plantWheat():
    print('WHEEEEAAAT')
    # open crop menu
    selectCrops()
    # select wheat icon
    try:
        plantCoords = list(pag.locateAllOnScreen('images/wheat.png', region=gameRegion))
        if  len(plantCoords) == 1: # crop not already selected
            pag.click(plantCoords[0][0:2])
        plantCrop()
    except: # cant afford 
        print('POOR')

def plantCotton():
    print('COOOOOOOTON')
    # open crop menu
    selectCrops()
    # select cotton icon
    try:
        plantCoords = list(pag.locateAllOnScreen('images/cotton.png', region=gameRegion))
        if  len(plantCoords) == 1: # crop not already selected
            pag.click(plantCoords[0][0:2])
        plantCrop()
    except: # cant afford 
        print('POOR')

def plantPeanut():
    print('peanut')
    # open crop menu
    selectCrops()
    # select peanut icon
    try:
        plantCoords = list(pag.locateAllOnScreen('images/peanut.png', region=gameRegion))
        if  len(plantCoords) == 1: # crop not already selected
            pag.click(plantCoords[0][0:2])
        plantCrop()
    except: # cant afford 
        print('POOR')

def plantCrop():
    # slight delay and cursor move for the first plot to register
    pag.moveTo(*coords['farmSpots'][0])
    # click every farm square
    for tile in coords['farmSpots']:
        pag.click(tile)
        try: pag.locateCenterOnScreen('images/selectedCropMenu.png', region=gameRegion)
        except: break

def passYear():
    try: 
        playCoords = pag.locateCenterOnScreen('images/play.png', region=gameRegion)
        pag.moveTo(playCoords)
        pag.click(playCoords) # end of year screen
        time.sleep(3)
        play2Coords = pag.locateCenterOnScreen('images/play2.png', region=gameRegion)
        pag.click(play2Coords) # continue
        try: # click accept on the event if we go negative
            pag.click(pag.locateCenterOnScreen('images/accept.png'))
        except: pass
    except:
        print('error starting new year')

def cornSpam():
    print('corninator')
    while True:
        if keyboard.is_pressed('x'): break
        plantCorn()
        time.sleep(0.1)
        passYear()

def buyUpgrades():
    print('checking for upgrades')
    selectUpgrades()
    try: pag.click(pag.locateCenterOnScreen('images/phone.png'))
    except:
        try: pag.click(pag.locateCenterOnScreen('images/road.png'))
        except: 
            try: pag.click(pag.locateCenterOnScreen('images/school.png'))
            except: 
                try: pag.click(pag.locateCenterOnScreen('images/rep.png'))
                except: 
                    try: pag.click(pag.locateCenterOnScreen('images/insurance.png'))
                    except: return

def ThirdWorldFarmer():
    print('john farmer has been activated')
    while True:
        if keyboard.is_pressed('x'): break
        plantCorn()
        time.sleep(0.1)
        buyUpgrades()
        time.sleep(0.1)
        passYear()

main()
