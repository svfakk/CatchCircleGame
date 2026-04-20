import turtle

turtle_screen = turtle.Screen()
turtle_screen.bgcolor("Yellow")
turtle_screen.title("Turtle Python")

turtle_instance = turtle.Turtle()
turtle_instance.color("Red")

def shrinkingsquare (size):
    for i in range(4):
        turtle_instance.forward(size)
        turtle_instance.right(90)
        size = size - 5

shrinkingsquare(300)
shrinkingsquare(280)
shrinkingsquare(260)
shrinkingsquare(240)
shrinkingsquare(220)
shrinkingsquare(200)
shrinkingsquare(180)
shrinkingsquare(160)
shrinkingsquare(140)
shrinkingsquare(120)
shrinkingsquare(100)
shrinkingsquare(80)
shrinkingsquare(60)
shrinkingsquare(40)
shrinkingsquare(20)

turtle.done()