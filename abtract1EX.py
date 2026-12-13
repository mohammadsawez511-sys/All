from abc import ABC,abstractmethod
class data(ABC):


    def __init__(self,a):
        self.a = a+1000
        
    # abtract method 
    @abstractmethod
    def display(self):
        pass

    # abtract method 
    @abstractmethod 
    def show(self):
        pass 


    def mymethod(self):
        print("-----------this is concerate method----------")


class newdata(data):

    def __init__(self, a,b):
        super().__init__(a)
        self.b = a - b
        print("hello")
    def display(self):
        print("--------this is implementaion of display--------")

    def show(self):
        print("--------this is implementation of show---------- ")    

    def show_data(self):
        print(self.a)
        print(self.b)

A1 = newdata(10,50)
A1.display()
A1.show()        
A1.mymethod()
A1.show_data()
