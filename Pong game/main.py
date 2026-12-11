from turtle import Turtle , Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Score

import time 
screen =  Screen()

screen.bgcolor("black")
screen.setup(width=800 , height=600)
screen.title("Pong Game") 
screen.tracer(0)


r_paddle = Paddle((350 , 0))
l_paddle = Paddle((-350 , 0))

ball = Ball()
l_score = Score((-170 , 260))
r_score = Score((170 , 260))
finish = Score((0,20))
finish.clear()
 
screen.listen()
screen.onkey(l_paddle.go_up  , "w" )
screen.onkey(l_paddle.go_down , "s" )

screen.onkey(r_paddle.go_up  , "Up" )
screen.onkey(r_paddle.go_down , "Down" )

game_is_on = True
while game_is_on:
    screen.update()
    
    time.sleep(ball.move_speed)

    ball.move()

    #detect collision with the wall
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.y_bounce()

    #detect collision with paddles
    if ball.distance(r_paddle) < 50 and ball.xcor() > 320 or ball.distance(l_paddle) < 50 and ball.xcor() < -320:
        ball.x_bounce()

    #detect ball out of bounds
    if ball.xcor() > 380:
        l_score.increase_score()
        ball.reset_position()

    if ball.xcor() < -380:
        r_score.increase_score()
        ball.reset_position()

    if l_score.score == 5:
        print("Left Player Won!!!")
        finish.game_over()
        game_is_on=False

    if r_score.score == 5 :
        print("Right Player Won!!!")
        finish.game_over()
        game_is_on=False

    

screen.exitonclick()