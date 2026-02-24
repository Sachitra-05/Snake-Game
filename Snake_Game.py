from turtle import Turtle, Screen
import time
import random
screen=Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("My Snake Game")
screen.tracer(0)
screen.listen()

t=0.15

UP=90
DOWN=270
LEFT=180
RIGHT=0

score=0

score_writer=Turtle()

food=Turtle("circle")
food.penup()
food.shapesize(0.7,0.7)
food.color("blue")
food.speed("fastest")


block_1=Turtle("square")
block_1.color("green")

bodies=[]
block_1.penup()


def up():
    if block_1.heading() != DOWN:
        block_1.setheading(UP)
def down():
    if block_1.heading() != UP:
        block_1.setheading(DOWN)
def left():
    if block_1.heading() != RIGHT:
        block_1.setheading(LEFT)
def right():
    if block_1.heading() != LEFT:
        block_1.setheading(RIGHT)

def move_snake():
     block_1.forward(10)
        
def refresh():
    food_x=random.randint(-270,270)
    food_y=random.randint(-270,270)
    food.goto(food_x, food_y)
     
screen.onkey(up, "Up")
screen.onkey(down, "Down")
screen.onkey(left, "Left")
screen.onkey(right, "Right")

turn_on=True

refresh()

def display_score():
    score_writer.color("white")
    score_writer.penup()
    score_writer.goto(0,270)
    score_writer.write(f"Score = {score} ", align="center", font=("Aerial", 20, "normal"))
    score_writer.hideturtle()
    

while turn_on:
    display_score()
    screen.update()
    time.sleep(t)
    
    if block_1.xcor()>=300 or block_1.ycor()>=300 or block_1.xcor()<=-300 or block_1.ycor()<=-300:
        turn_on=False
        
    elif block_1.distance(food)<15:
        score+=1
        refresh()
        score_writer.clear()
        new_block=Turtle("square")
        new_block.color("white")
        new_block.penup()
        bodies.append(new_block)
        
        if t>0.04:
            t-=0.009
#             print(t)
    for index in range(len(bodies)-1,0,-1):
        x=bodies[index-1].xcor()
        y=bodies[index-1].ycor()
        bodies[index].goto(x,y)
        
    if len(bodies)>0:
        x1=block_1.xcor()
        y1=block_1.ycor()
        bodies[0].goto(x1,y1)
        
    move_snake()
    
    for index in bodies:
        if index.distance(block_1)<5:
            turn_on=False
        

with open("High_Score.txt") as h:
    high_s = h.read()
    high_score = int(high_s)
    if score>=high_score:
        high_score=score

with open("High_Score.txt","w") as f:
    f.write(str(high_score))

if turn_on==False:
    writer=Turtle("square")
    writer.color("yellow")
    writer.write(f"Game Over. Your Score is {score}.\nHighest Score is {high_score}.", align="center", font=("Algerian", 20, "normal"))
    # writer.write(f"\nHighest Score is {high_score}.", align="center", font=("Algerian", 20, "normal"))
    score_writer.clear()

        
        
        
screen.exitonclick()