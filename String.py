driver="araviNDH p"
print(driver.lower())
print(driver.upper())
print(driver.capitalize())
'''output
aravindh p
ARAVINDH P
Aravindh p'''
#--------------------------------------------------------------------------------------
mobile_no="8608537201"
masked_left=mobile_no[:2]
masked_right=mobile_no[-2:]
print(masked_left)
#86(fetching 1st 2 no)
print(masked_right)
#01(fetching last 2 no)
masked_mob=mobile_no[:2]+'******'+mobile_no[-2:]
print(masked_mob)
#86******01
#-----------------------------------------------------------------------------------
song='shaPE OF You'
artist= 'AraVINdh'
formatted=f"{song.title()} - {artist.title()}"
print(formatted)
#Shape Of You - Aravindh(making camel casing)
#-----------------------------------------------------------------------------------
location='Chennai'
new_location=location.replace('Chennai','Trichy')
print(new_location)
#----------------------------------------------------------------------------------
message="your booking id is: U123456. Keep it safe."
booking_id1=message.split(':')[1]#after collan index1
booking_id2=message.split(':')[0]#before collan index0
print(booking_id1)#U123456. Keep it safe.
print(booking_id2)#your booking id is
booking_id=message.split(':')[1].split('.')[0].strip()#STRIP used to remove empty spaces
print(booking_id)#U123456
#----------------------------------------------------------------------------------
promo="use zomoto100 to get first offer"
if "zomoto100" in promo:
    print("Offer applied")#to check the word is there or not
#----------------------------------------------------------------------------------
feedback="driver was polite yestreday when we spoke"   
print(feedback.find('polite')) #display starting index of the word(11)
#----------------------------------------------------------------------------------
#to get 1st letter from names
name="Ganesh Aravindh"
initial=([word[0].upper() for word in name.split()])
initial1="".join([word1[0].upper()for word1 in name.split()])
print(initial)#['G', 'A'] it will come in list to come seperately we need join
print(initial1)#GA
#--------------------------------------------------------------------------------
#to get count of words
line="The trip was amazing and the car was clean"
word_length=len(line.split())
print (word_length)



