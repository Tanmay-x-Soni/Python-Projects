from turtle import Turtle

ALIGNMENT = "center"
FONT = ("Arial" , 16 , "normal")

class ScoreBoard(Turtle):

    def __init__(self , positions):
        super().__init__()
        self.level = 1
        self.color("black")
        self.penup()
        self.goto(positions)
        self.hideturtle()
        self.level_update()

    def level_update(self):
        self.write(f"Level : {self.level}" , align= "left" , font= FONT)

    def increase_level(self):
        self.level += 1
        self.clear()
        self.level_update()

    def game_over(self):
        self.write("Game over." , align = ALIGNMENT , font = FONT)