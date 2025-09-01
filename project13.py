import turtle

screen = turtle.Screen()
screen.bgcolor("lightblue")

dharani = turtle.Turtle()
dharani.shape("turtle")
dharani.color("purple")
dharani.pensize(3)
dharani.speed(2)

for _ in range(4):
    dharani.forward(200)
    dharani.left(90)

screen.exitonclick()
