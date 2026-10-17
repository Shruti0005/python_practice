from turtle import Turtle

SCORE_FONT = ("courier", 60, "normal")
SCORE_ALIGN = "center"

class Scoreboard(Turtle):
    
    def __init__(self):
        super().__init__()
        self.color("White")
        self.penup()
        self.hideturtle()
        self.l_score = 0
        self.r_score = 0
        self.update_scoreboard()
        
    def update_scoreboard(self):
        self.clear()
        self.goto(-100, 200)
        self.write(self.l_score, align=SCORE_ALIGN, font=SCORE_FONT)
        self.goto(100, 200)
        self.write(self.r_score, align=SCORE_ALIGN, font=SCORE_FONT)
        
    def l_point(self):
        self.l_score += 1
        self.update_scoreboard()
        
    def r_point(self):
        self.r_score +=1
        self.update_scoreboard()
        