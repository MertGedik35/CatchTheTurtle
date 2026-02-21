import turtle as t
import random

t_screen = t.Screen()
t_screen.title("Python - Catch The Turtle")
t_screen.bgcolor("light green")

score = 0
remaining_time = 10
game_running = True

# Skor
skor_turtle = t.Turtle()
skor_turtle.hideturtle()
skor_turtle.penup()
skor_turtle.color("black")
skor_turtle.goto(-380, 260)
skor_turtle.write(f"Skor: {score}", font=("Arial", 24, "bold"))

# Süre
time_turtle = t.Turtle()
time_turtle.hideturtle()
time_turtle.penup()
time_turtle.color("black")
time_turtle.goto(250, 260)
time_turtle.write(f"Süre: {remaining_time}", font=("Arial", 24, "bold"))

# Turtle
t_instance = t.Turtle()
t_instance.shape("turtle")
t_instance.color("white")
t_instance.shapesize(2)
t_instance.penup()

# Oyun Bitti 
game_running_turtle = t.Turtle()
game_running_turtle.hideturtle()
game_running_turtle.penup()
game_running_turtle.color("red")
game_running_turtle.goto(-120, 0)

def update_time():
    time_turtle.clear()
    time_turtle.write(f"Süre: {remaining_time}", font=("Arial", 24, "bold"))

def update_score():
    skor_turtle.clear()
    skor_turtle.write(f"Skor: {score}", font=("Arial", 24, "bold"))

def random_position_turtle():
    x = random.randint(-350, 250)
    y = random.randint(-200, 250)
    t_instance.goto(x, y)

def move_turtle():
    if game_running:
        random_position_turtle()
        t_screen.ontimer(move_turtle, 600)

def countdown():
    global remaining_time, game_running
    if remaining_time > 0:
        remaining_time -= 1
        update_time()
        t_screen.ontimer(countdown, 1000)
    else:
        game_running = False
        t_instance.hideturtle()
        t_instance.onclick(None)
        game_running_turtle.write("Oyun Bitti !!!", font=("Arial", 28, "bold"))

def turtle_clicked(x, y):
    global score
    if game_running:
        score += 1
        update_score()

t_instance.onclick(turtle_clicked)

random_position_turtle()
move_turtle()
countdown()

t.mainloop()