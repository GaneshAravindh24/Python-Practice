import sys


full_name=sys.argv[1]

email=full_name.lower().replace(" ",".")+"@company.com"

print("\n--Your Profile")
print("Full name"+full_name)
print("email"+email)