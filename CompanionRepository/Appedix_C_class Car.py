class Car:
    # Initialize a car with a color and optional starting speed
    def __init__(self, color, speed=0):
        self.color = color
        self.speed = speed

    # Increase the car's speed by the given number of miles per hour
    def accelerate(self, mph):
        self.speed += mph


# Create a red car with the default speed of 0
car1 = Car("red")

# Create a blue car using a keyword argument
car2 = Car(color="blue")

# By default, an object prints its memory location
car1
#