from turtle import Turtle , Screen
from player import Player
from car_manager import CarManager
from scoreboard import ScoreBoard
import time
screen = Screen()
screen.bgcolor("white")
screen.setup(height=600 , width=600)
screen.title("Turtle Crossing Capstone Game")
screen.tracer(0)

player = Player()
car_manager =CarManager()
finish = ScoreBoard((0,250))
finish.color("Black")
finish.clear()
level = ScoreBoard((-260 ,250))




screen.listen()

screen.onkey( player.go_up , "Up" )


game_is_on=True

while game_is_on:
    screen.update()
    time.sleep(0.1)

    car_manager.create_cars()
    car_manager.move_cars()
    

    #detect collison with car
    for car in car_manager.all_cars:

        if car.distance(player) < 20:
            finish.game_over()
            game_is_on=False

    #detect if player reaches finish line
    if player.ycor() > 270 :
        player.goto(0 , -275)
        level.increase_level()
        car_manager.level_up()
        



screen.exitonclick()