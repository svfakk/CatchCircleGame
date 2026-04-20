import turtle

turtle_screen = turtle.Screen()
turtle_screen.bgcolor("black")
turtle_screen.title("Python Turtle")

turtle_instance = turtle.Turtle()

turtle_color = ["blue", "red", "green", "white", "purple", "pink", "orange", "yellow", "light blue", "grey"]

for i in range(10):
    turtle_instance.color(turtle_color[i % 9])
    turtle_instance.circle(10 * i)
    turtle_instance.circle(-10 * i)
    turtle_instance.left(i)

turtle.done()