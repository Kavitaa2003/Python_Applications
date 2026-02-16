
def EmployeeInfo(Name = "Kavita", Age = 22, Salary = 1000, City = "Pune"):
    print("Name   : ",Name)
    print("Age    : ",Age)
    print("Salary : ",Salary)
    print("City   : ",City)

def main():

    EmployeeInfo(Age = 26, Name = "Rahul", City = "Pune", Salary = 2000.50) #correct
    EmployeeInfo()
if __name__ == "__main__":
    main()



def EmployeeInfo(Name, Age, Salary, City = "Pune"):
    print("Name   : ",Name)
    print("Age    : ",Age)
    print("Salary : ",Salary)
    print("City   : ",City)

def main():

    EmployeeInfo("Rahul",26,2000.50)
    EmployeeInfo("Rahul",26,2000.50,"Nasik") #correct
if __name__ == "__main__":
    main()