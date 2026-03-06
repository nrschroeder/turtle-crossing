import random
from turtle import Turtle

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 5


class CarManager(Turtle):
    current_speed = STARTING_MOVE_DISTANCE

    def __init__(self):
        super().__init__()
        random_color = random.choice(COLORS)
        self.color(random_color)
        self.shape("square")
        self.shapesize(stretch_len=2, stretch_wid=1)
        self.penup()
        self.goto(310, random.randint(-250, 250))
        self.setheading(180)
        self.move_speed = CarManager.current_speed

    def move_car(self):
        self.forward(self.move_speed)

    def increase_car_speed(self):
        self.move_speed += MOVE_INCREMENT
        CarManager.current_speed += MOVE_INCREMENT



