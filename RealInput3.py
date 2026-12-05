'''So if we didnt pass two parameter in the RealInput2 it will fail
 so we need to write a check to stop it
 RealInput3.py aravindh p
  [0]             [1]   [2]-index
  [1]             [2]   [3]-length'''
import sys

if len(sys.argv)==2:
    print("Give both names")
    sys.exit()

full_name=sys.argv[1]

last_name=sys.argv[2]


email=full_name.lower().replace(" ",".")+last_name+"@tcs.com"

print("---Your Profile----")
print("full_name "+full_name)
print("Last_name"+last_name)
print("email "+email)




