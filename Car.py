class Car:
    
 def __init__(self,make,model,year):
    self.make=make
    self.model=model
    self.year=year

 def display_info(self):
    print(f"Car Make: {self.make},  Model: {self.model}, Year: {self.year}")

 def start_engine(self):
    print(f"The engine of the {self.year} {self.make} {self.model} is now running")

car1=Car("Toyota", "Corolla", 2022)
car1.display_info()
car1.start_engine()

car2=Car("BMW", "Corolla", 2023)
car2.display_info()
car2.start_engine()


car3=Car("Audi", "Cac", 2024)
car3.display_info()
car3.start_engine()