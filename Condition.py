age=15
if age>=18:
    print("you can vote")
else:
    print("can't vote")
#--------------------------------------------------------------------------------------
mark=75
if mark>=90:
    print("Grade A")
elif mark>=70:
    print("Grade B")
elif mark>=50:
    print("Grade C")
else:
    print("Fail") 
#----------------------------------------------------------------------------------
age=18
has_licence='yes'
if age>=18:
    if has_licence=="yes":
        print("You can drive")
    else:
        print("Need licence")
else:
    print("Too Young")  
#----------------------------------------------------------------------------------
mark=55
attendance=75
if mark>=55 and attendance>=70:
    print("Allowed")
else:
    print("Not Allowed")
#------------------------------------------------------------------------------------
data_balance=1.5
recharge_amount=200
if recharge_amount>=299 or data_balance>=1:
    print("You are eligible for bonus data")
else:
    print("Not eligible")
#----------------------------------------------------------------------------------
order_amount=1000
day='Sat'
membership='no'

if(order_amount>=1000 and day in ['Sat','Sun']) or membership=='gold':#in is used to pass multiple values for a variable
    print("20% discount")
else:
    print("no discount")




