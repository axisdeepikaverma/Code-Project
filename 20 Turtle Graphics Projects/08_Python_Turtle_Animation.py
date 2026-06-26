

# Code with thedvcoding
from turtle import*
from colorsys import*

tracer(50)
bgcolor('black')
pensize(2)
h = 0

for j in range(50):
    h = j /50
    color(hsv_to_rgb(h,1,1))
    goto(0,0)
    for i in range(80):
        circle(i * 0.4, 100)
        right(90)
    right(72)
done()
