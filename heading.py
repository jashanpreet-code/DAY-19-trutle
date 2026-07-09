import turtle

wd = turtle.Screen()
skk = turtle.Turtle()

for i in range(4):
    skk.forward(100)
    ad = skk.heading()
    skk.write(str(ad))
    skk.backward(100)
    skk.right(90)


wd.exitonclick()





