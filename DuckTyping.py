#related to polymorphism
#Duck Typing : It is concept where the type of an object is determined 
#by its behaviour not by its class 

class InkjetPrinter:
    def printdocument(self,document):
        print("Inkjet Printer printing : ",document)

class LaserPrinter:
    def printdocument(self,document):
        print("Laser Printer printing : ",document)
    
class PDFWriter:
    def printdocument(self,document):
        print(f"Saving {document} as PDF")
    
def Startprinting(Device):
    Device.printdocument("Mavellous Notes")

def main():
    Startprinting(InkjetPrinter())
    Startprinting(LaserPrinter())
    Startprinting(PDFWriter())

main()
