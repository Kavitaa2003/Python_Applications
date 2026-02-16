class Arithematic:
    def __init__(self,A,B):
        self.No1 = A
        self.No2 = B
        print("Object gets created succesfully")

    def Addition(self):
        Ans = 0
        Ans = self.No1 + self.No2
        return Ans

    def Substraction(self):
        Ans = 0
        Ans = self.No1 - self.No2
        return Ans

obj1 = Arithematic(11,10) # Arithmatic(id(obj1),11,10) --> __init__(id(obj1),11,10)
obj2 = Arithematic(21,20) # Arithmatic(id(obj2),21,20) --> __init__(id(obj2),21,20)

ret = obj1.Addition()
print("Addition is : ",ret) #Addition(id(obj1)) -->Addition(1000)

ret = obj2.Substraction()
print("Substraction is : ",ret) #Substraction(id(obj2)) -->Substraction(1000)


    