# Code with thedvcoding
import turtle
import colorsys
sq = turtle.Turtle()
turtle.title('thedvcoding')
s = turtle.Screen()
s.setup(width=600, height=670)
turtle.bgcolor('black')
c=0.10
turtle.tracer(2)

for i in range(600):
    p = colorsys.hsv_to_rgb(c, 1, 0.99)
    sq.pencolor(p)
    c+=0.003
    sq.fd(i)
    sq.lt(170)
    sq.rt(18)
    sq.lt(30)

turtle.done()