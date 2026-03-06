import random
import time
from turtle import Screen
from player import Player, FINISH_LINE_Y
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

# player
player = Player()
# move player
screen.listen()
screen.onkey(player.move_player, "Up")

# scoreboard
score = Scoreboard()

# cars
new_car = CarManager()
cars = []

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()

    if random.randint(1, 6) == 1:
        cars.append(CarManager())
    for car in cars:
        car.move_car()
        if player.distance(car) < 19:
            game_is_on = False
            score.game_over()

    if player.ycor() >= FINISH_LINE_Y:
        score.level_up()
        player.reset_player()
        for car in cars:
            car.hideturtle()
            car.clear()
        cars.clear()

screen.exitonclick()
