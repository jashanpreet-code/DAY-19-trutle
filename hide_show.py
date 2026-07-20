import turtle

wd =  turtle.Screen()
skk = turtle.Turtle()

for i in range(5):
    skk.hideturtle()
    skk.write(skk.isvisible())
    skk.forward(100)
    skk.right(144)
    skk.forward(100)
    skk.showturtle()
    skk.write(skk.isvisible())

    
skk.fillcolor("red")


wd.exitonclick()