class Vehicle:
    def __init__(self,name,max_speed,mileage):
        self.name=name
        self.max_speed=max_speed
        self.mileage=mileage
    
    def show(self):
        print("Vehicle Name:",self.name,"Max Speed:",self.max_speed,"Mileage:",self.mileage)

obj=Vehicle("Tesla",240,12)
obj.show()