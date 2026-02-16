# Accept : Multiple Parameter
# Return : One Value (11)
def Marvellous1(Value1, Value2):    #positional argument
    print("Inside Marvellous1 : ",Value1, Value2)
    return 11

def main():
    Result = None
    Result = Marvellous1("Pyhton",21)
    print("Return Value is : ",Result)
    
if __name__ == "__main__" :
    main()