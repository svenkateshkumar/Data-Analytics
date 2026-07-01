print("Hello")
a ="hello";

def fn_name():
    print()

print(type(a))


student_name ="Hary"
age =18
print(student_name)

print(student_name,"IS STUDYING CS" )
print(age+4)
print_1=1
age_of_per =10
Age =20
print(Age)
print(print_1)
if(age <18):
    print("Minor")
else:
    print("Major")

#  Type casting

i =10
j =str(i)
print("J Val",type(j))

list_student =[1,"Renu","ABC_College",False]
list_age =(100,2,3,4,"Str")
modify_age =list(list_age)
print(type(modify_age))
modify_age[2] =20
print(modify_age)

print("Tuple values",list_age[4])
print(type(list_age))
# Place
list_student.insert(11,"UAE")
list_student.append("IN")
print(len(list_student))
position =2
# print(position <len(list_student))
if(position <len(list_student)):
    list_student[position] ="Sree college"
# print(list_student[10])
else :
    print("Not in range")

print(list_student)

#  Age is mmandatory for selling product
age_parms =(1,16,18)
user_input =16
if user_input in age_parms:
    print("Not allowed")
else :
    print("Allowed")
def my_method(a,b):
    return a+b;

visa_person ={
    "name":"john",
    "age":21,
    "country":"In",
    "name":"se",
    "age":"se"
}
print(len(visa_person))

x = ('apple', 'banana', 'cherry')
x_dict = {"type" :('apple', 'banana', 'cherry')
 , 'name' : 'banana'}
x = ['apple', 'banana', 'cherry']

print(x_dict.get("type"))
print(x_dict["name"])


x = {'type' : 'fruit', 'name' : 'banana'}
x["type_new"]="red"

x.update({"type_new_update":"us"})
print(x)
x.pop("type_new_update")
x.popitem()
print(x)

# x.clear()
# print(id(x))
# del x
print(x)

dict_values ={"name":"kum","age":18}
for i in dict_values.keys() :
    print(i,dict_values[i])

for i in dict_values :
    print(i,dict_values[i])

for i in dict_values.values() :
    print(i)

for key,column in dict_values.items() :
    print(key,column)

dict_new =dict_values.copy()
dict_values['hellp']="hold"
print(dict_values)

# Consider this syntax:
a = {'name' : 'John', 'age' : '20'}
b = {'name' : 'May', 'age' : '23'}
customers = {'c1' : a, 'c2' : b}
# what will be a correct syntax for printing the name 'May'?


print(customers['c2']['name'])
# print(customers.c2.b['name'])
# print(customers.c2.name)
#  Set - No Duplicate will not be allowed and order will not be maintained
thisset = {"apple", "banana", "cherry","apple"}
print(thisset)
thisset.add("grapes")
print(thisset)

indian_fruits ={"mango","berry"}
indian_fruits.add("strawberry")
indian_fruits.add("strawberry")

thisset.update(indian_fruits)
thisset.discard("human")
print(thisset)
# thisset.remove("human")
print(thisset)

thisset.pop()
print(thisset)
thisset.clear()
print(len(thisset))

# del thisset
# print(thisset)

set_example ={"a","b"}
for i in set_example:
    print(i)

basket_1 ={"APPLE","ORANGE",2}

basket_2 ={"APPLE2","ORANGE"}

basket_3 = basket_1| basket_2
print(basket_3)

basket_3 = basket_1.union(basket_2)
print(basket_3)

x = frozenset({"apple", "banana", "cherry"})
print(x)
y={"a","b","c"}
print(y)

for i in range(10):
    print(i)


a = 33
b = 200
if b > a or b ==1:
  print("b is greater than a")
elif b <a :
  pass
  
  print("ba is greater than a")
  pass
else:
    print("Hi")  

i =3
while i>1:
    print("Hi")
    i=i-1
    continue;
name =0
# other than zero everything is true
print(bool(name))



print(my_method(2,3))

x =lambda a : a+10
print(x(10))

def sum(a):
    return a+10

import calculation as calc

print(calc.add(4,5))

try:
  print(s)
except:
#   send an email
  print("An exception occurred")

try:
  
  print(s)
except NameError:
  print("Variable x is not defined")

except:
  print("Something else went wrong")

finally:
   print("Finally exexute safe")

try:
  f = open("demofile.txt")
  try:
    f.write("Lorum Ipsum")
  except:
    print("Something went wrong when writing to the file")
  finally:
    f.close()
except:
  print("Something went wrong when opening the file")

finally:
   print("No action")


