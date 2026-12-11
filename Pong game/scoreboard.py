from turtle import Turtle

ALIGNMENT = "center"
FONT = ("Arial" , 20 , "normal")

class Score(Turtle):

    def __init__(self , positions):
        super().__init__()
        self.score = 0
        self.color("white")
        self.penup()
        self.goto(positions)
        self.hideturtle()
        self.score_update()

    def score_update(self):
        self.write(f"Score : {self.score}" , align= ALIGNMENT , font= FONT)

    def increase_score(self):
        self.score += 1
        self.clear()
        self.score_update()

    def game_over(self):
        self.write("Game over." , align = ALIGNMENT , font = FONT)