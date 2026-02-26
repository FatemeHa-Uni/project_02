class Rectangle:
    def __init__ (self, height, width):
        self.width = width
        self.height = height

    def area (self):
        return self.height * self.width
        
    def primeter (self):
        return 2* (self.height + self.width)
    
    def isSquare (self):
        return self.width == self.height 