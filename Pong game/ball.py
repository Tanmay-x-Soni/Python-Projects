from turtle import Turtle
import random 
ALIGNMENT = "center"
FONT = ("Arial" , 16 , "normal")


class Ball(Turtle):

    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.penup()
        self.color("blue")
        self.x_move = 10
        self.y_move = 10
        self.move_speed = 0.1
    def move(self):
        new_x = self.xcor() + self.x_move
        new_y = self.ycor() + self.y_move
        self.goto(new_x , new_y)
    
    def y_bounce(self):
        self.y_move *= -1

    def x_bounce(self):
        self.move_speed *= 0.9
        self.x_move *= -1

    def reset_position(self):
        self.home()
        self.x_bounce()
        self.move_speed = 0.1

    def game_over(self):
        # self.home()
        self.goto(0,0)
        self.write("Game over." , align = ALIGNMENT , font = FONT)

