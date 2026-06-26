
#code with thedvcoding
import turtle
import colorsys

t=turtle.Turtle()
screen=turtle.Screen()
screen.bgcolor("black")
t.pensize(3)
t.speed(0)
a=100
b=0

for k in range(110):
    c=colorsys.hsv_to_rgb(b,1,0.8)
    b+=1/a
    t.color(c)
    t.left(250)
    t.forward(k*2)
    t.right(40)
    t.backward(k*3)
    t.circle(60,90)