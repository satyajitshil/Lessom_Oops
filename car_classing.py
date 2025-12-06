class vehicle:
    def __init__(self, max_speed, mileage):
        self.max_speed = max_speed
        self.mileage = mileage

ferrari = vehicle(340, 6.7)
print(ferrari.max_speed)
print(ferrari.mileage)