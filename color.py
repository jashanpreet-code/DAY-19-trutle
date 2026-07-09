import turtle
import random


turtle.colormode(255)
wd = turtle.Screen()
skk = turtle.Turtle()


cl = random.randrange(0,255)
sd = 10
for i in range(100):
    skk.forward(100)
    skk.color((random.randrange(0,255),random.randrange(0,255),random.randrange(0,255)))
    skk.right(90)
    skk.penup()
    skk.forward(10 + sd)
    skk.pendown()
    sd += 5
    skk.forward(sd)
    skk.width(i)
    skk.speed(i)


wd.exitonclick()





