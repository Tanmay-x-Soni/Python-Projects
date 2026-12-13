from turtle import Turtle

ALIGNMENT = "center"
FONT = ("Arial" , 16 , "normal")


class Score(Turtle):

    def __init__(self):
        super().__init__()
        self.score = 0
        with open("PROJECTS_PY/Snake_game/data.txt" , mode="r") as data:
            self.high_score = int(data.read())
        self.high_score = data
        self.color("White")
        self.penup()
        self.goto(x=0 , y= 270)
        self.hideturtle()
        self.score_update()

    def score_update(self):
        self.clear()
        self.write(f"Score = {self.score}    High Score = {self.high_score}" , align = ALIGNMENT , font = FONT)
    
    def increase_score(self):
        self.score +=1
        self.score_update()


    def reset(self):
        if self.score > self.high_score:
            self.high_score = self.score
            with open("PROJECTS_PY/Snake_game/data.txt" ,  mode = "w") as data:
                data.write(f"{self.high_score}")
            
        self.score = 0 
        self.score_update()