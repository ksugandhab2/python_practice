class Temperature:
    def __init__(self , celsius):
        self.celsius=celsius
        
    def to_farenheit(self):
        return (self.celsius * 1.8) + 32
    
    def to_kelvin(self):
        return self.celsius + 273.15
    
t1=Temperature(100)
print("Celsius:",t1.celsius)
print("Farenheit: ",t1.to_farenheit())
print("Kelvin: ",t1.to_kelvin())