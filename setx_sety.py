import turtle

wd = turtle.Screen()
skk = turtle.Turtle()

for i in range(100):
    skk.setx(10 + i)
    skk.sety(10 + i)
    
wd.exitonclick()
