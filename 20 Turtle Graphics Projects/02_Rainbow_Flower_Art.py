#code with thedvcoding
from turtle import *
from colorsys import *

bgcolor("black")
speed(0)
pensize(2)
tracer(2)
h = 0
for i in range(350):
    h += 0.0021
    c = hsv_to_rgb(h, 1, 1)
    color(c)
    goto(0, 0)
    circle(180 - i / 4, -60)
    circle(40)
    circle(180 - i / 4, 60)
    right(50)
done()