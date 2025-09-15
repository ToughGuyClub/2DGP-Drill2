import math
from pico2d import *

open_canvas()

# fill here
grass = load_image('grass.png')
character = load_image('character.png')

x = 400.0
y=90.0
MoveRect=True
Up = False
Down=False
Right=True
Left=False
angle = 270
while(1):
    clear_canvas()
    grass.draw_now(400,30)
    character.draw_now(x,y)
    if(MoveRect):
        if(Right):
            x = x + 2
            if(x==400):
                MoveRect=False
            if(x >= 750):
                Right=False
                Up=True
        elif(Up):
            y = y + 2
            if(y >= 550):
                Up=False
                Left=True
        elif(Left):
            x = x - 2
            if(x <= 50):
                Left=False
                Down=True
        elif(Down):
            y = y - 2
            if(y <= 90):
                Down=False
                Right=True
    elif(MoveRect==False):
        dx=x
        dy=y
        radians=math.atan2( 300,400)
        x= 400+210*math.cos(math.radians(angle))
        y= 300+210*math.sin(math.radians(angle))
        if(angle>=630):
            MoveRect=True
            x=400
            y=90
            angle=270
        angle+=2


    delay(0.01)


