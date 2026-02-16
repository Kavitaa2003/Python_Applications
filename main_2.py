def Multiplication(No1,No2):
    Ans = 0   #Local Variable
    Ans = No1 * No2
    return Ans

def main():

    No1 = 0
    No2 = 0
    Mult = 0 

    No1 = int(input("Enter First Number : "))
    No2 = int(input("Enter Second Number : "))
    Mult = Multiplication(No1,No2)
    print("Multiplication is : ",Mult)

#Starter
if __name__ == "__main__":
    main()




