import math
radius = float(input("Enter the radius of the circle: "))
def circle_area(radius):
    """Calculate the area of a circle given its radius."""
    return math.pi * radius ** 2
def circle_circumference(radius):
    """Calculate the circumference of a circle given its radius."""
    return 2 * math.pi * radius
print(f"Area of the circle: {circle_area(radius)}")
print(f"Circumference of the circle: {circle_circumference(radius)}")
