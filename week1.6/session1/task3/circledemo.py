# Week 1.6, Session 1: Task 3

# Write a program here to create a Circle object and test its
# various features, including inherited methods
# (see README.md for more details)

from point import Point
from shapes import Circle


circle = Circle(2.5, Point(0.0, 0.0))

# test prints
print(circle)
print(f"Area = {circle.area()}")
print(f"Perimeter = {circle.perimeter()}")

# move it
circle.set_position(Point(2.8, 5.7))
print(circle)

# change colour
circle.set_colour("pink")
print(circle)