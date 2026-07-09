import turtle

wn = turtle.Screen()
wn.bgcolor("light green")
skk = turtle.Turtle()
skk.color("blue")
sd =10

for i in range(1000):
    skk.forward(sd)
    skk.right(90)
    skk.forward(10)
    sd += 5
    skk.speed(sd)