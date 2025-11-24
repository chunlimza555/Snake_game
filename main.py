from turtle import Screen
from snake import Snake
from food import Food
from scoreboard import Scoreboard
import time


# Initial
screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)


snake = Snake()
food = Food()
scoreboard = Scoreboard()





screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")

# Turn on the game
game_is_on = True

while game_is_on:
    screen.update()
    time.sleep(0.1) # Using this to delay the movement speed
    snake.move()

    # Detect collision with food.
    if snake.head.distance(food) < 15:
        food.refresh()
        snake.extend()
        scoreboard.increase_score()


    # Detect collision with wall
    if snake.head.xcor() > 290 or snake.head.xcor() < -290 or snake.head.ycor() > 290 or snake.head.ycor() < -290:
        game_is_on = False
        scoreboard.game_over()

    # Detect collision with tail
    for segment in snake.segments[1:]: # Add slicing method [1:] [start:end:increment]
        # # By pass the head segment.
        # if segment == snake.head:
        #     pass
        # If head collides with any segment in the tail:
        if snake.head.distance(segment) < 10:
            # Trigger game_over
            game_is_on = False
            scoreboard.game_over()





screen.exitonclick()