from PIL import Image
import pytesseract as pytes

def readMoney(image_path):
    money = pytes.image_to_string(Image.open(image_path))
    print("money read: " + money)
    return money

readMoney('images/tesseract/round money.png')