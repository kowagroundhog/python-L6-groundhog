from pycat.core import Window, Sprite, KeyCode, Scheduler
from pycat.extensions.turtle import Turtle
import random

window = Window(width = 2560, height = 1000)

class MovableTurtle(Turtle):
    def on_create(self):
        self.pen_up()
    def on_update(self, dt):
        if window.is_key_pressed(KeyCode.UP):
            turtle.y += 10
        if window.is_key_pressed(KeyCode.DOWN):
            turtle.y += -10
        if window.is_key_pressed(KeyCode.RIGHT):
            turtle.x += 10
        if window.is_key_pressed(KeyCode.LEFT):
            turtle.x += -10
        if window.is_key_down(KeyCode. S):
            for oo in range(4):
                turtle.move_forward(50)
                turtle.turn_right(90)
           
turtle = window.create_sprite(MovableTurtle, image = "img/car pro.png", scale = 0.5)

turtle.position = (200, 250)

turtle.pen_width = (5)


window.run()