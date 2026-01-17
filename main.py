class Driver:
    def __init__(self, name, car, rating):
        self.name = name
        self.car = car
        self.rating = rating

    def info(self):
        return f"{self.name} | {self.car} | Reyting: {self.rating}"


class Ride:
    def __init__(self, driver, km):
        self.driver = driver
        self.km = km

    def calculate_price(self):
        base_price = 5000
        return base_price + self.km * 3000


driver = Driver("Ali", "Gentra", 4.9)
ride = Ride(driver, 10)

print(driver.info())
print("Narx:", ride.calculate_price(), "so‘m")
