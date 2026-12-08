'''names=['saravana','gowtham','aravindh','kumar','rahul']
for i in names:
    print(i.upper())#To capitalize everything'''
#----------------------------------------------------------------------------------
'''entered_pin=''
correct_pin='5020'
while entered_pin!=correct_pin:
    entered_pin=input('Enter the correct Pin:')
print('Access granted')'''
#----------------------------------------------------------------------------------
'''#we can use names=[1,2,3,4,5,6]
for i in range(10):#range function will create 10 values 0 to 9 
    if i==5:
        break
    print(i)#0 1 2 3 4'''
#----------------------------------------------------------------------------------
'''n=[10,-2,-4,11]#to get positive num alone
for i in n:
    if i<0:  
        continue
    print(i)#10 11'''
#-----------------------------------------------------------------------------------        
n=[10,-2,-4,11]
for i in n:
    pass#to write future logic but code should not throw error for incomplete
#-----------------------------------------------------------------------------------
'''count=5

while count>0:
    print(f"Countdown:{count}")
    count-=1
print('Time is up')'''
#----------------------------------------------------------------------------------
items=[]
while True:
    item=input("Add item(type done after adding all):")
    if item.lower()=='done':
        break
    items.append(item)
print("Items in cart:",items)
#----------------------------------------------------------------------------------


    
