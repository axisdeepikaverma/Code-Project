#code with thedvcoding
import turtle as t
import colorsys as cs
import time

t.setup(800, 800)
t.tracer(0)   
t.width(4)
t.bgcolor("black")

def square(x):
    for i in range(4):
        t.fd(x)
        t.lt(90)

h = 0

for i in range(100):
    c = cs.hsv_to_rgb(h, 1, 1)
    t.pencolor(c)
    h += 0.01
    square(i * 3)
    t.right(10)
    
    t.update()        
    time.sleep(0.03)  

t.done()