import multiprocessing
import time
import os

def SumEven(No):
    print("PID of SumEven : ",os.getpid()) #sumeven 101
    print("PPID of SumEven : ",os.getppid()) #21 main
    sum = 0
    for i in range(2,No+1,2):
        sum = sum + i
    print("sum of even is : ",sum)

def SumOdd(No):
    print("PID of SumOdd : ",os.getpid()) #sumodd 51
    print("PPID of SumOdd : ",os.getppid()) #main
    sum = 0
    for i in range(1,No+1,2):
        sum = sum + i
    print("sum of odd is : ",sum)

def main():
    print("PID of main : ",os.getpid()) #21
    print("PPID of main : ",os.getppid()) #cmd 11

    start_time = time.time()

    t1 = multiprocessing.Process(target =SumEven, args = (100000000,))

    t2 = multiprocessing.Process(target= SumOdd, args = (100000000,))

    t1.start()
    t2.start()

    t1.join()
    t2.join()
    
    end_time = time.time()

    print("Total time is : ",end_time-start_time)

if __name__ == "__main__":
    main()