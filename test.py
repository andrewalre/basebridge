import time
import keyboard
import random
text = '. , ! ? '
for letter in text:
    if letter.isupper():
        time.sleep(random.random()/4+0.1)
        keyboard.press('Shift')
        time.sleep(random.random()/4+0.1)
        keyboard.press(letter)
        time.sleep(random.random()/4+0.1)
        keyboard.release(letter)
        keyboard.release('Shift')
    elif letter == '!' or letter == '?':
        time.sleep(random.random()/4+0.1)
        keyboard.press('Shift')
        time.sleep(random.random()/4+0.1)
        keyboard.press(letter)
        time.sleep(random.random()/4+0.1)
        keyboard.release(letter)
        keyboard.release('Shift')
    elif letter == ',' or letter =='.':
        keyboard.press('Alt')
        keyboard.press('Shift')
        keyboard.release('Shift')
        keyboard.release('Alt')
        
        time.sleep(random.random()/4+0.1)
        keyboard.press(letter)
        time.sleep(random.random()/4+0.1)
        keyboard.release(letter)
        
        keyboard.press('Alt')
        keyboard.press('Shift')
        keyboard.release('Shift')
        keyboard.release('Alt')
        time.sleep(random.random()/4+0.1)
    else:
        time.sleep(random.random()/4+0.1)
        keyboard.press(letter)
        time.sleep(random.random()/4+0.1)
        keyboard.release(letter)
#  /  1 7 
# /  ! ? 
# /  ! ? /  ! & . , ! , 