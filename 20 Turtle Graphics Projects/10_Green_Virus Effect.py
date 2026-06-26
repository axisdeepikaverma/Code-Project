# Code with thedvcoding
import turtle
import random

screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Green Virus Effect")
pen = turtle.Turtle()
pen.speed(0)
pen.width(2)
pen.color("lime")   
pen.penup()
pen.goto(0, 0)
pen.pendown()
for i in range(300):
    pen.forward(i * 0.8)
    pen.right(91)
    pen.circle(20)

    if i % 25 == 0:
        pen.penup()
        pen.goto(random.randint(-300,300), random.randint(-300,300))
        pen.pendown()

turtle.done()