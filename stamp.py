import turtle

wd = turtle.Screen()
skk = turtle.Turtle()
sd = 5

for i in range(100):
    skk.forward(sd)
    skk.stamp()
    skk.right(90)
    skk.forward(10)
    sd += 5
    skk.speed(i)
    
    
    
wd.exitonclick()