import random


class Car:
    def __init__(self, registration_number, max_speed):
        self.registration_number = registration_number
        self.max_speed = max_speed
        self.current_speed = 0
        self.travelled_distance = 0

    def accelerate(self, change):

        self.current_speed = max(0, min(self.max_speed, self.current_speed + change))

    def drive(self, hours):
        self.travelled_distance += self.current_speed * hours



new_car = Car("ABC-123", 142)

new_car.accelerate(30)
new_car.accelerate(70)
new_car.accelerate(50)
print(f"Speed After Start: {new_car.current_speed} km/h")

new_car.accelerate(-200)
print(f"Speed After Break: {new_car.current_speed} km/h")


cars = []
for i in range(1, 11):
    cars.append(Car(f"ABC-{i}", random.randint(100, 200)))

race_on = True
while race_on:
    for car in cars:
        car.accelerate(random.randint(-10, 15))
        car.drive(1)

        if car.travelled_distance >= 10000:
            race_on = False


print(f"\n{'Plate':<10} | {'Max Speed':<10} | {'Last Speed':<10} | {'Distance':<10}")
print("-" * 50)
for car in cars:
       print(f"{car.registration_number:<10} | {car.max_speed:<10} | {car.current_speed:<10} | {car.travelled_distance:<10.1f} km")