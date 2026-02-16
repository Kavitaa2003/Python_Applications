import time

def Factorial(no):
    fact = 1

    for i in range(1,no+1):
        fact = fact * i 
        
    return fact

def main():
    
    Value = int(input("Enter Number : "))

    Start_Time = time.time()
    print("Start Time is : ",Start_Time)

    Result = Factorial(Value)

    End_Time = time.time()
    print("End Time is : ",End_Time)
    
    print(f"Factorial of {Value} is : ",Result)

    print("Total Execution is : ",End_Time-Start_Time)
    
if __name__ == "__main__":
    main()