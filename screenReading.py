from PIL import Image
import pytesseract as pytes

def readMoneyFromImage(image): # requires image to be an PIL.Image object
    print('detecting text...')
    amount = pytes.image_to_string(image, config='--psm 7, --tessedit_char_whitelist=$0123456789')
    # print(f"unprocessed:{amount}")
    amount.strip()
    amount = amount.replace(",", "")
    amount = amount.replace("$", "")
    try: 
        money = int(amount)
        # print(f"processed:{money}")
        return money
    except: 
        print('error reading money value')
        return None

def readPricesFromImage(image): # requires image to be an PIL.Image object
    print('detecting text...')
    prices = pytes.image_to_string(image, config='--psm 7, --tessedit_char_whitelist=$0123456789')
    print(f"raw output: {prices}")
    prices = prices.split('$')
    print(prices)

    