class Point_of_sale:
    def __init__(self,name,age):
        self.name =name
        self.__age =age

    def get_age(self):
        return self.__age
    
    def set_age(self,age):
        if age > 18:
            self.__age = age
        else:
            print("Age must be above 18")
    def eligblity_sale(age):
        if(age >self.__age)":
            print("Eligible") 
    
c1 =Point_of_sale("Kumar",15)
c1.eligblity_sale(30)

    


        

    