PI = 3.14
print("Inside Module : ",__name__)

def add(No1,No2):
    ans = 0 
    ans = No1 + No2
    return ans

def sub(No1,No2):
    ans = 0 
    ans = No1 - No2
    return ans

def Summation(data):
    Sum = 0
    for i in range(len(data)):
        Sum = Sum + data[i]
    return Sum

def CheckEven(No):
    return (No % 2 == 0)

def Increment(No):
    return No + 1

def Add(A,B):
    return A + B; 

def filterX(Task, Elements):
    Result = list()

    for no in Elements:
        Ret = Task(no)

        if(Ret == True):
            Result.append(no)

    return Result

def mapX(Task,Elements):
    Result = list()

    for no in Elements:
        Ret = Task(no)
        Result.append(Ret)
        
    return Result

def reduceX(Task,Elements):
    Sum = 0

    for no in Elements:
        Sum = Task(Sum,no)

    return Sum