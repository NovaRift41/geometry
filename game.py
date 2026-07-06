import turtle
import random

# screen
screen = turtle.Screen()
screen.title("Geometry Jump")
screen.setup(width=800, height=400)
screen.bgcolor("orange")
screen.tracer(0)

# ground
ground = turtle.Turtle()
ground.hideturtle()
ground.color("brown")
ground.penup()
ground.goto(-400, -100)
ground.pendown()
ground.goto(400, -100)

# player
player = turtle.Turtle()
player.shape("square")
player.color("yellow")
player.penup()
player.goto(-250, -75)

# obstacle
obstacle = turtle.Turtle()
obstacle.shape("square")
obstacle.color("gray")
obstacle.penup()
obstacle.goto(350, -75)

# score text
writer = turtle.Turtle()
writer.hideturtle()
writer.color("white")
writer.penup()
writer.goto(-370, 150)

# game over text
message = turtle.Turtle()
message.hideturtle()
message.color("white")
message.penup()

# variables
ground_y = -75
jump_speed = 0
gravity = 1
obstacle_speed = 6
score = 0
game_running = True
obstacle_passed = False


def update_score():
    writer.clear()
    writer.write(f"Score: {score}", font=("Arial", 18, "normal"))


def jump():
    global jump_speed

    # jump only if player is on the ground
    if player.ycor() <= ground_y:
        jump_speed = 18


def game_over():
    global game_running

    game_running = False
    message.goto(-120, 30)
    message.write("GAME OVER", font=("Arial", 30, "bold"))


def game_loop():
    global jump_speed, score, obstacle_speed, obstacle_passed

    if game_running:
        # jump physics
        player.sety(player.ycor() + jump_speed)
        jump_speed = jump_speed - gravity

        # stop player on the ground
        if player.ycor() < ground_y:
            player.sety(ground_y)
            jump_speed = 0

        # move obstacle
        obstacle.setx(obstacle.xcor() - obstacle_speed)

        # score when obstacle passes player
        if obstacle.xcor() < player.xcor() and obstacle_passed == False:
            score = score + 1
            obstacle_passed = True
            update_score()

            if score % 3 == 0:
                obstacle_speed = obstacle_speed + 1

        # reset obstacle
        if obstacle.xcor() < -420:
            obstacle.goto(420, -75)
            obstacle_passed = False

        # collision
        if abs(player.xcor() - obstacle.xcor()) < 25 and abs(player.ycor() - obstacle.ycor()) < 25:
            game_over()

        screen.update()
        screen.ontimer(game_loop, 20)


screen.listen()
screen.onkey(jump, "space")

update_score()
game_loop()

screen.mainloop()

