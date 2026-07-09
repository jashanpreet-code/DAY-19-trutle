import turtle

wd = turtle.Screen()
skk = turtle.Turtle()

skk.fillcolor('red')
skk.begin_fill()

for i in range(5):
    skk.forward(100)
    skk.right(144)

skk.end_fill()
skk.hideturtle()
wd.exitonclick()