#code with thedvcoding
import turtle
import colorsys
t = turtle.Turtle()
screen = turtle.Screen()
screen.bgcolor('black')
t.speed(0)
t.pensize(2)
h = 0.0
for i in range(250):
    c = colorsys.hsv_to_rgb(h, 1, 1)
    t.pencolor(c)
    h += 0.005

    t.circle(5 - i, 100)
    t.left(80)
    t.circle(5 - i, 100)
    t.right(100)
turtle.done()