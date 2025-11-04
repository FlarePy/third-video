import turtle
import colorsys

screen = turtle.Screen()
screen.bgcolor('black')
screen.setup(800, 600)
t = turtle.Turtle()
t.speed(0)
t.hideturtle()

for i in range(360):
    color = colorsys.hsv_to_rgb(i/360, 1.0, 1.0)
    t.color(color)
    t.forward(i * 2)
    t.left(166)