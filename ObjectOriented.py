class Arithematic:
    def Addtion(self, a, b):
        return a + b

    def Substraction(self, a, b):
        return a - b

no1 = 0
no2 = 0
ans = 0

no1 = int(input("Enter the first number : "))
no2 = int(input("Enter second number : "))

ans = Arithematic().Addtion(no1,no2)
print("Addtion is : ",ans)

ans = Arithematic().Substraction(no1,no2)
print("Substraction is : ",ans)