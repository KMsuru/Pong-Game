from turtle import Turtle

class Ball(Turtle):

    def __init__(self):
        super().__init__()              # () is always needed in both super and init method
        self.color("white")
        self.shape("circle")
        self.penup()
        self.x_move = 10
        self.y_move = 10
        self.move_speeed = 0.1

    def move(self):
        new_x = self.xcor() + self.x_move
        new_y = self.ycor() + self.y_move
        self.goto(new_x, new_y)           # always imp to move

    def bounce_y(self):
        self.y_move *= -1                  # for collision with y
        self.move_speeed *= 0.9

    def bounce_x(self):
        self.x_move *= -1                 # for collision with x
        self.move_speeed *= 0.9

    def reset_position(self):
        self.goto(0,0)
        self.move_speeed = 0.1
        self.bounce_x()