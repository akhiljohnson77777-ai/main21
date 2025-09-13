import turtle

screen = turtle.Screen()
screen.bgcolor("lightblue")

pen = turtle.Turtle()
pen.color("darkblue")  
pen.pensize(10)  


for _ in range(4):
    pen.forward(200)  
    pen.right(90)  

pen.hideturtle()
turtle.done()