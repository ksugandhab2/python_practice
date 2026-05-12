class Rectangle:
    def __init__(self,length,width):
        self.length=length
        self.width=width
        
    def area(self):
        print("Area =",self.length * self.width)

    def perimeter(self):
        print("Perimeter =",2*(self.length + self.width))

rect=Rectangle(10,4)
rect.area()
rect.perimeter()
