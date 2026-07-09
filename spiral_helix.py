import turtle

wd = turtle.Screen()
skk = turtle.Turtle()

for i in range(10):
    skk.circle(5 * i)
    skk.circle(-5 * i)
    skk.left(i)
    skk.speed(i)

skk.undo()
wd.exitonclick()
