def Display(a,b,c,d):
    print(a,b,c,d)

def main():
    #Display(10,10)   Not Allowed - Less Argumnets
    #Display(10,20,30,40,50)  Not Allowed - Extra Argumnets
    Display(10,20,30,40)  #Allowed Exact Argumnets

if __name__ == "__main__":
    main()