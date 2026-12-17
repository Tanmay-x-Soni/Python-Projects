import pandas
import turtle

from pathlib import Path

BASE_DIR = Path(__file__).parent

image = BASE_DIR / "blank_states_img.gif"
data = pandas.read_csv(BASE_DIR / "50_states.csv")

screen = turtle.Screen()
screen.title("U.S. States Game")

screen.addshape(image)

turtle.shape(image)

all_states = data.state.to_list()

guessed_states = []
writer = turtle.Turtle()
while len(guessed_states) <50 :

    answer_state = screen.textinput(title= f"{len(guessed_states)}/50 States Correct" , prompt = "What's another state name?").title()
    
    if answer_state in all_states and answer_state not in guessed_states:
        guessed_states.append(answer_state)

    if answer_state is None:
        break

    answer_state = answer_state.title()

    if answer_state == "Exit":
        missing_states = []
        for state in all_states:
            if state not in guessed_states:
                missing_states.append(state)
        new_data = pandas.DataFrame(missing_states , columns=["States"])
        new_data.to_csv("PRACTICES-100days/Day25/us-states-game/states_to_learn.csv")
        break
    if answer_state in all_states:
        guessed_states.append(answer_state)
        writer.hideturtle()
        writer.penup()
        state_data = data[data.state == answer_state]
        writer.goto(state_data.x.item() , state_data.y.item())   #item() returns the first element of a given row
        writer.write(answer_state)    
    
screen.exitonclick()

