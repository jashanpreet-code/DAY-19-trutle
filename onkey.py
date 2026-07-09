import turtle

wd=  turtle.Screen()
skk = turtle.Turtle()

def ads():
        skk.forward(100)    
        skk.right(90)

skk.speed(2)
turtle.listen()
turtle.onkey(ads,'l')
turtle.done()




