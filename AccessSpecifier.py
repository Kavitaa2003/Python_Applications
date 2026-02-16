class Demo:
    def __init__(self):
        self.No1 = 10   #public
        self._No2 = 20  #protected
        self.__No3 = 30 #private

obj = Demo()
print("No1 : ",obj.No1)
#print("No2 : ",obj.No2) #access by child class
#print("No3 : ",obj.No3) #no one can access 