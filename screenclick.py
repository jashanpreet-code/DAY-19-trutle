import turtle
import random

col = ['red','yellow','blue','green','white','black','orange','pink']

def fnc():
    asd = random.randint(0,7)
    wd.bgcolor(col[asd])

wd = turtle.Screen()
turtle.onscreenclick(fnc)
wd.mainloop()   