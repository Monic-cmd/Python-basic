import turtle
import time
import math
#bg
s=turtle.Screen()
s.bgcolor("black")
s.register_shape("sun.gif")
s.register_shape("earthf.gif")
s.register_shape("earthb.gif")
s.register_shape("earthl.gif")
s.register_shape("earthr.gif")

#sun
t=turtle.Turtle()
t.shape("sun.gif")
t.goto(0,0)

#ellipse
t=turtle.Turtle()
t.shape("earthf.gif")
t.penup()
t.goto(0,-250)

t.shape("earthr.gif")
t.goto(500,0)

t.shape("earthb.gif")
t.goto(0,250)

t.shape("earthl.gif")
t.goto(-500,0)
time.sleep(0.03)












    
