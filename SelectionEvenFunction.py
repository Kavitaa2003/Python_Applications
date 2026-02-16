#Procedural Approach Used = def keyword is used

def CheckEven(no):

    if(no % 2 == 0):
        print("It is Even")
    else:
        print("It is Odd")

def main():
    CheckEven(no = 22) #Keyword Argument
    CheckEven(23) #positional argument
    CheckEven(22.3)

if __name__ == "__main__":
    main()