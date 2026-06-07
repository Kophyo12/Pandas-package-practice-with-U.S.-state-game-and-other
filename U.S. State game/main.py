import turtle
import pandas as pd

screen = turtle.Screen()
screen.title("U.S. State game")
image = "./blank_states_img.gif"

screen.addshape(image)
turtle.shape(image)


state_lists = pd.read_csv("./50_states.csv")
all_states = state_lists["state"].tolist()
guessed_states = []
missed_states= []

while len(guessed_states) < 50:
    answer = screen.textinput(title=f"{len(guessed_states)}/50 guessed", prompt="Enter a state")

    if answer == "Exit":
        missed_states = [state for state in all_states if state not in guessed_states]
        #for state in all_states:
        #   if state not in guessed_states:
        #        missed_states.append(state)
        new_data = pd.DataFrame(missed_states)
        new_data.to_csv("./states_to_learn.csv")
        print("Number of state you don't know " + f"{len(missed_states)} states")
        break


    answer = answer.title()
    if answer not in all_states:
        screen.textinput(title=f"{answer} not in the list", prompt="Enter a state")
    if answer in all_states and answer not in guessed_states:
        guessed_states.append(answer)
        t = turtle.Turtle()
        t.hideturtle()
        t.penup()
        state_data = state_lists[state_lists["state"] == answer]
        t.goto(state_data["x"].item(),state_data["y"].item())
        t.write(state_data["state"].item())


print(missed_states)

screen.exitonclick()




