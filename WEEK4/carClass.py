class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
    def info(self):
        return f"Araç bilgileri: {self.year} model {self.brand} {self.model}"

Car1 = Car("BMW", "i520", 2025)
Car2 = Car("Mercedes", "C200", 2024)
print(Car1.info())
print(Car2.info())
