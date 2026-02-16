def Summation(data):
    Sum = 0
    for i in range(len(data)):
        Sum = Sum + data[i]
    return Sum

def main():
    Size = 0 
    Value = 0
    Result = 0
    
    print("Enter the numebr of elements : ")
    Size = int(input())

    Data = list()

    print("Enter the element : ")
    for i in range(Size):
        Value = int(input())
        Data.append(Value)

    Result = Summation(Data)
    print("The Summation is : ",Result)

if __name__ == "__main__":
    main()
