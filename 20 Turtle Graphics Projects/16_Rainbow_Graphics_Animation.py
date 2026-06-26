# Code with thedvcoding
import turtle
import colorsys
sq = turtle.Turtle()
turtle.title('thedvcoding')
s = turtle.Screen()
# s.setup(width=600, height=670)
turtle.bgcolor('Black')
c=70
turtle.tracer(2)

for i in range(200):
    p = colorsys.hsv_to_rgb(c, 1, 0.99)
    sq.pencolor(p)
    c+=0.003
    sq.fd(i)
    sq.bk(c)
    sq.lt(45)
    sq.fd(c)
    sq.lt(180)
    sq.bk(c)
    sq.goto(0,0)
turtle.done()