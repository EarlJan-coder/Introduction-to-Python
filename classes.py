# COnstructor = is a function that gets called at the time of creating the object
class Point:
    def __init__(self, x, y): # This is a constructor
        self.x = x
        self.y = y
    
    def move(self):
        print("move")
        
    def draw(self):
        print("draw")
        

action = Point(10, 20)
print(action.y)
action.move()