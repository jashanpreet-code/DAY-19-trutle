import turtle

wd = turtle.Screen()
skk = turtle.Turtle()


d = ['classic','square','triangle','circle','arrow','turtle']
skk.begin_fill()
for i in range(6):
    skk.shape(d[i])
    skk.forward(100)
    skk.right(144)
    skk.forward(100)
    skk.fillcolor("red")
    
skk.end_fill()

wd.exitonclick()






