from keras.models import model_from_json
import numpy as np
from PIL import Image
import keyboard
import time
from mss import mss

is_exit = False

def exit():
    global is_exit
    is_exit = True
    
keyboard.add_hotkey("esc", exit)
mon = {"top":345, "left":920, "width":270, "height":100}
sct = mss()

width = 125
height = 50


model = model_from_json(open("model.json", "r").read())
model.load_weights("trex_.weights.h5")


labels = ["Down", "Right", "Up"]

framerate_time = time.time()
counter = 0
i = 0
delay = 0.65
key_down_pressed = False
while True:
    
    img = sct.grab(mon)
    im = Image.frombytes("RGB", img.size, img.rgb)
    im2 = np.array(im.convert("L").resize((width, height)))
    im2 = im2 / 255
    
    X = np.array([im2])
    X = X.reshape(X.shape[0], width, height, 1)
    r = model.predict(X)
    
    result = np.argmax(r)
    
    if result == 1:
        
        keyboard.press(keyboard.KEY_DOWN)
        key_down_pressed = True
        
    elif result == 2:
        
        if key_down_pressed:
            keyboard.release(keyboard.KEY_DOWN)
            
        time.sleep(delay)
        keyboard.press(keyboard.KEY_UP)
        
        if i < 100:
            time.sleep(0.2)
        elif 100 < i and i < 5000:
            time.sleep(0.2)
        else:
            time.sleep(0.17)
            
        keyboard.press(keyboard.KEY_DOWN)
        keyboard.release(keyboard.KEY_DOWN)
    
    counter += 1
    
    if(time.time() - framerate_time) > 1:
        
        counter = 0
        framerate_time = time.time()
        if i<= 50:
            delay -= 0.005
        else:
            delay -= 0.01
        if delay < 0:
            delay = 0
            
        print("*****************************")
        print("Down: {} \nRight:{} \nUp: {} \n".format(r[0][0],r[0][1],r[0][2]))
        i += 1
        if(i % 500 == 0):
            print("i:%",i)
            
        
        