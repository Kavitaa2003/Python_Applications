class Demo:
    #class variable 
    No = 10
    def __init__(self,A,B):
        self.Value1 = A
        self.Value2 = B

print("Class variable : ",Demo.No) #10

obj1 = Demo(11,21)
obj2 = Demo(51,101) 

print("Instance variable of obj1 : ",obj1.Value1,obj1.Value2) # 11 21 
print("Instance variable of obj2 : ",obj2.Value1,obj2.Value2) # 51 101
