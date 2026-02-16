import threading
import time

def SumEven(No):
    sum = 0
    for i in range(2,No+1,2):
        sum = sum + i
    print("sum of even is : ",sum)

def SumOdd(No):
    sum = 0
    for i in range(1,No+1,2):
        sum = sum + i
    print("sum of odd is : ",sum)

def main():
    start_time = time.time()
    print(start_time)
    SumEven(100000000)
    SumOdd(100000000)
    end_time = time.time()
    print(end_time)

    print("Total time is : ",end_time-start_time)

if __name__ == "__main__":
    main()