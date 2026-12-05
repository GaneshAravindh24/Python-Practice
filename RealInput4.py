'''Suppose we dont know how many arguments will pass that time we will give sys.argv[1:]'''
''' full_name=sys.argv[1:]
    print(full_name)
python RealInput4.py aravindh p m l
['aravindh', 'p', 'm', 'l']

full_name="",join(sys.argv[1:])
'''
import sys

if len(sys.argv)==2:
    print("Give both names")
    sys.exit()
#to pass multiple arguments
full_name="".join(sys.argv[1:])

print(full_name)



'''
email=full_name.lower().replace(" ",".")+"@tcs.com"

print("---Your Profile----")
print("full_name "+full_name)
print("email "+email)
'''



