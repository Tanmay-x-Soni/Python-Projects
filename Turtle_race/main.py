from turtle import Turtle , Screen 
import random


screen = Screen()

screen.setup(width=500,height=400)

color = ["red" , "blue" , "green" , "black" , "pink" , "purple"]
y_positions = [-70 , -40 , -10 , 20 , 50  , 80]



def turtle_positions(position_index):

    new_turtle.goto(x=-230 , y=y_positions[position_index])
    
is_race_on=False

user_bet = screen.textinput(title="Place a bet." , prompt="Which turtle will win the race? Enter a color: ").lower()

if user_bet:
    user_bet = user_bet.lower()

all_turtles =[]

for turtle_index in range(0 , 6):
    new_turtle=Turtle(shape="turtle")
    new_turtle.color(color[turtle_index])
    new_turtle.penup()
    turtle_positions(turtle_index)
    all_turtles.append(new_turtle)

if user_bet:
    is_race_on = True

if user_bet in color:
    is_race_on = True
    
while is_race_on:
    for current_turtle in all_turtles:
        random_distance = random.randint(0,10)
        current_turtle.forward(random_distance)

        if current_turtle.xcor() >230:
            winning_turtle = current_turtle.pencolor()
            if user_bet== winning_turtle:
                print(f"You won , The winner was {winning_turtle}.")
            else:
                print(f"You lost , The winner is {winning_turtle} turtle.")
            is_race_on=False
            break

        

    




screen.exitonclick()