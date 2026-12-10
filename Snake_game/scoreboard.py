from turtle import Turtle

ALIGNMENT = "center"
FONT = ("Arial" , 16 , "normal")


class Score(Turtle):

    def __init__(self):
        super().__init__()
        self.score = 0
        self.color("White")
        self.penup()
        self.goto(x=0 , y= 270)
        self.hideturtle()
        self.score_update()

    def score_update(self):
        self.write(f"Score = {self.score}" , align = ALIGNMENT , font = FONT)
    
    def increase_score(self):
        self.score +=1
        self.clear()
        self.score_update()

    def game_over(self):
        # self.home()
        self.goto(0,0)
        self.write("Game over." , align = ALIGNMENT , font = FONT)