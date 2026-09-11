import pynput as pyin
import os 

class Coord_Clicker:
    def __init__(self, coordFilePath, coordName, coordNum, nextClicker=None):
        self.clickCounter = 0
        self.coordFile = coordFilePath
        self.coordName = coordName
        self.coordNum = coordNum
        self.nextClicker = nextClicker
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

def getCoords():
    farmPlot = Coord_Clicker('coords/laptop/farmPlotCoords.txt', 'farm plot', 18)
    farmUpgradePlot = Coord_Clicker('coords/laptop/farmUpgradeCoords.txt', 'farm upgrade', 4)
    farmPlot.nextClicker = farmUpgradePlot
    animalPlot = Coord_Clicker('coords/laptop/animalCoords.txt', 'animal', 8)
    farmUpgradePlot.nextClicker = animalPlot
    animalUpgradePlot = Coord_Clicker('coords/laptop/animalUpgradeCoords.txt', 'animal upgrade', 7)
    animalPlot.nextClicker = animalUpgradePlot
    menu = Coord_Clicker('coords/laptop/menuCoords.txt', 'menu', 5)
    animalUpgradePlot.nextClicker = menu
    crop = Coord_Clicker('coords/laptop/cropCoords.txt', 'crop', 4)
    menu.nextClicker = crop
    livestock = Coord_Clicker('coords/laptop/livestockCoords.txt', 'livestock', 4)
    crop.nextClicker = livestock
    cropUpgrade = Coord_Clicker('coords/laptop/cropUpgradeCoords.txt', 'crop upgrade', 5)
    livestock.nextClicker = cropUpgrade
    livestockUpgrade = Coord_Clicker('coords/laptop/livestockUpgradeCoords.txt', 'livestock upgrade', 3)
    cropUpgrade.nextClicker = livestockUpgrade
    # main upgrade buy button must be added manually to line 1 (since u usually dont have enought money to buy it)
    mainUpgrade = Coord_Clicker('coords/laptop/mainUpgradeCoords.txt', 'main upgrade', 6)
    livestockUpgrade.nextClicker = mainUpgrade
    endTurn = Coord_Clicker('coords/laptop/endTurnCoords.txt', 'end turn', 1)
    mainUpgrade.nextClicker = endTurn

    farmPlot.getCoords()

def getRegions():
    print("Hello, please click on the NW and SE corners of the following regions")
    gameRegion = Coord_Clicker('coords/laptop/gameRegion.txt', 'game region', 2)
    moneyRegion = Coord_Clicker('coords/laptop/moneyRegion.txt', 'money region', 2)
    gameRegion.nextClicker = moneyRegion
    cropCostRegion = Coord_Clicker('coords/laptop/cropCostRegion.txt', 'crop cost region', 2)
    moneyRegion.nextClicker = cropCostRegion

    gameRegion.getCoords()


getCoords()