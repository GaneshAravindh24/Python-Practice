#To call a function from some other file
from functions import add2
#key file_name key    function_name

result=add2(1,3)
print(result)
#----------------------------------------------------------------------------------
#To pass any number of arguments use *args
def add(*args):
    total=0
    for num in args:
        total+=num
    return total

print(add(1,2,3))
#-----------------------------------------------------------------------------------
#To pass key:value example name:aravindh age:18 use **Kwargs 
def Create_profile(**kwargs):
    for key,value in kwargs.items():
        print(f"{key}:{value}")

Create_profile(Name="Aravindh",Age=28,Job="Tech Consultant")

    