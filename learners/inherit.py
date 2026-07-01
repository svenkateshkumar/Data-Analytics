#  Inheritance

class Parent() :
    group="1"

class Child(Parent):
    pass
    group3 ="3"

child1 = Child()
parent1 = Parent()
# print(parent1.group3)
# child1.group ="2"
print(child1.group)

