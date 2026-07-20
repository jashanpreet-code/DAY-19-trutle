import turtle


wd = turtle.Screen()
skk = turtle.Turtle()

sd = 10
for i in range(100):
    skk.forward(100)
    skk.right(90)
    skk.penup()
    skk.forward(10 + sd)
    skk.pendown()
    sd += 5
    skk.forward(sd)
    skk.width(i)
    skk.speed(i)


wd.exitonclick()





