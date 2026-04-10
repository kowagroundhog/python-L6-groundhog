from pycat.core import Window, Sprite, KeyCode, Scheduler
from pycat.extensions.turtle import Turtle
import random

window = Window(width = 2560, height = 1000)

turtle = window.create_sprite(Turtle, image = "img/car pro.png", scale = 0.5)

turtle.position = (200, 250)

turtle.pen_width = (5)

def turtle_move():
    turtle.turn_right(random.randint(-45, 45))
    turtle.move_forward(random.randint(1, 50))
    turtle.pen_color = (random.randint(1, 225), random.randint(1, 225), random.randint(1, 225))

def draw(size):
    for xD in range(4):
        for _ in range(10):
                turtle.pen_up()
                turtle.move_forward(size/20)
                turtle.pen_down()
                turtle.move_forward(size/20)
        turtle.turn_left(90)

oo = 20
for sb in range(25):
    turtle.pen_down()
    for groundhog in range(36):
        turtle.turn_left(10)
        draw(oo)
    turtle.pen_up()
    turtle.turn_left(random.randint(-20, 20))
    turtle.move_forward(120)
    oo += 20
turtle.pen_down()
turtle.pen_width = (5)

Scheduler.update(turtle_move, 0.01)

window.run()