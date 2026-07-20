import turtle

wd = turtle.Turtle()
skk = turtle.Screen()

for i in range(10):
    wd.forward(100)
    wd.right(144) 
    wd.forward(100)
    wd.turtlesize(i+1)
    wd.tilt(i * 10)
    
skk.exitonclick()