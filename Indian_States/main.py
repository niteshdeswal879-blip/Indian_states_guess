import turtle
import pandas

screen=turtle.Screen()
tim = turtle.Turtle()
image="india-outline-map (1).gif"
screen.addshape(image)
turtle.bgpic(image)
non=[]
different=[]
data=pandas.read_csv("States.csv")
while len(non)<29:
    answer=screen.textinput(title=f"States guessed {len(non)}/29",prompt="What's the name of another state",).title()
    states=data["states"].to_list()

    if answer=="Exit":
        for i in states:
            if i not in non:
                different.append(i)
        break

    if answer in states:
        tim.hideturtle()
        tim.penup()
        states_data=data[data["states"] == answer]
        tim.goto(states_data.x.values[0],states_data.y.values[0])
        tim.pendown()
        tim.write(answer,font=("Arial",8,"normal"))
        non.append(answer)

flik={
    "learn":different
}
you=pandas.DataFrame(flik)
you.to_csv("States_to_learn.csv",mode="w")

screen.exitonclick()

