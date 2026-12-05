import sys

full_name=sys.argv[1]
'''this we give 1 because while running we give file 
name(python <filename> parameter1-filename is 0 index so we give 1)
This is run using scheduler so normal run wont work in terminal we need to run
python <filename> parameter eg- python RealInput.py "Ganesh Aravindh"'''
last_name=sys.argv[2]

email=full_name.lower().replace(" ",".")+last_name+"@tcs.com"

print("---Your Profile----")
print("full_name "+full_name)
print("Last_name"+last_name)
print("email "+email)




