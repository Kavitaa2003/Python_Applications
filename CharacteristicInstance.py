import gc
class Demo:
    No1 = 10 #class variables
    No2 = 11
    
    def __init__(self):
        #Instance Variables 
        self.A = 101
        self.B = 201 
        print("Inside Constructor")

    def __del__(self):
        print("Inside Destructor")



print(Demo.No1) #10
print(Demo.No2) #11

obj = Demo()

print(obj.A) #101
print(obj.B) #201