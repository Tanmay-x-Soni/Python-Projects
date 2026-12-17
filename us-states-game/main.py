import pandas
import turtle

screen = turtle.Screen()
screen.title("U.S. States Game")

# addshape can be used to shape the screen as the image
image = "PRACTICES-100days/Day25/us-states-game/blank_states_img.gif"
screen.addshape(image)

turtle.shape(image)

# TO GET CORDINATES FROM A TURTLE SCREEN , USING A MOUSE CLICK
# def get_mouse_click_coor(x,y):
#     print(x,y)

# turtle.onscreenclick(get_mouse_click_coor)
# turtle.mainloop()   #keeps the turtle screen on (remove exit on click)

data = pandas.read_csv("PRACTICES-100days/Day25/us-states-game/50_states.csv") 
all_states = data.state.to_list()


guessed_states = []
while len(guessed_states) <50 :

    answer_state = screen.textinput(title= f"{len(guessed_states)}/50 States Correct" , prompt = "What's another state name?").title()
    # print(answer_state)

    if answer_state == "Exit":
        missing_states = []
        for state in all_states:
            if state not in guessed_states:
                missing_states.append(state)
        new_data = pandas.DataFrame(missing_states)
        new_data.to_csv("PRACTICES-100days/Day25/us-states-game/states_to_learn.csv")
        break
    if answer_state in all_states:
        guessed_states.append(answer_state)
        writer = turtle.Turtle()
        writer.hideturtle()
        writer.penup()
        state_data = data[data.state == answer_state]
        writer.goto(state_data.x.item() , state_data.y.item())   #item() returns the first element of a given row
        writer.write(answer_state)    
    #or writer.write(data.state.item())
    


screen.exitonclick()

