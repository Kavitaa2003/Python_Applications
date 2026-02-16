import os

def Factorial(no):
    fact = 1

    for i in range(1,no+1):
        fact = fact * i 
        
    return fact

def main():
    
    Value = int(input("Enter Number : "))

    Result = Factorial(Value)

    print(f"Factorial of {Value} is : ",Result)
    
if __name__ == "__main__":
    main()