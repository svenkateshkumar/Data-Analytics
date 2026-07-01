class Outer :
    def __init__(self):
        self.name ="Outer class"

    class Inner:
        def __init__(self,age):
            self.name ="Inner class"
            self.age =age

outer =Outer()
print(outer.name)
inner = outer.Inner("21")
print(inner.name)
print(inner.age)
