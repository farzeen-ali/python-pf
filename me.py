# turtles
import turtle

screen = turtle.Screen()
screen.bgcolor('black')

t = turtle.Turtle()

# t.color('red')
t.pensize(3)
# t.speed(1)
# t.forward(100)
# t.backward(50)
# t.left(90)
# t.right(45)

# # square
# for i in range(4):
#     t.forward(100)
#     t.right(90)

# # circle
# t.circle(80)

# # triangle
# for i in range(3):
#     t.forward(100)
#     t.left(120)

# t.color('cyan')

# t.speed(10)

# for i in range(300):
#     t.forward(i)
#     t.right(91)

t.color('magenta')
t.speed(10)

for i in range(50):
    t.forward(200)
    t.right(170)

turtle.done()