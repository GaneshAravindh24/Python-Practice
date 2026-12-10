'''def great():
    print("welcome")#if we run it wont work

great()#calling func it will work
#-----------------------------------------------------------------------------
def great(name):
    print(f"welcome {name}")#if we run it wont work

great("aravindh")#calling func with Parameter'''
#-----------------------------------------------------------------------------
def add(a,b):
    return a+b

result=add(1,3)
print(result)#4
#-----------------------------------------------------------------------------
def add1(a,b):
    print(a+b)

result=add1(1,3)#4
print(result)#none (print statement value cannot be assigned to a variable only return can do)
#------------------------------------------------------------------------------
def add2(a,b):
    return a+b