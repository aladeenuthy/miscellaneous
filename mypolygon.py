from swampy.TurtleWorld import *
import math

world = TurtleWorld()
bob = Turtle()


def square(t, length):
    for i in range(8):
        fd(t, length)
        lt(t, 45)


def polygon(t, n, length):
    angle = 360.0/n
    for i in range(n):
        fd(t, length)
        lt(t, angle)


def circle(r, t):
    circumference = 2 * math.pi * r
    n = int(circumference / 3) + 1
    length = circumference / n
    polygon(t, n, length)


polygon(bob, 7, 70)
circle()




