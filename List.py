# Creating lists for different apps
#maintain order based on index and mutable (we can change)
#Multiple datatypes allowed

playlist = ["Shape of You", "Naa Ready", "Believer", "Tum Hi Ho"]
artist=["aravindh","ganesh","Chandru","mosi"]
favourite_foods = ["Pizza", "Burger", "Dosa", "Biryani"]
recent_locations = ["Home", "Airport", "Work", "Mall"]
'''
print("Spotify Playlist:", playlist)
print("Zomato Foods: ", favourite_foods)
print("Uber Locations:", recent_locations)'''

#------------------------------------------------------------------------
'''#List methods
playlist.append("Wasted")# To add a value to list
print(playlist)#['Shape of You', 'Naa Ready', 'Believer', 'Tum Hi Ho', 'Wasted']

#to insert where we need append will be at last
playlist.insert(1,"Scared")# this one is the index the place where we need.need at 2nd pos
print("insert :",playlist)#insert : ['Shape of You', 'Scared', 'Naa Ready', 'Believer', 'Tum Hi Ho', 'Wasted']

playlist.remove("Naa Ready")#To remove specific one
print("Removed: ",playlist)#Removed:  ['Shape of You', 'Scared', 'Believer', 'Tum Hi Ho', 'Wasted']

playlist.pop()#to remove last value 
print("pop ",playlist)#pop  ['Shape of You', 'Scared', 'Believer', 'Tum Hi Ho']

playlist.reverse()
print("Reverse",playlist)


print("Count:",playlist.count("Scared"))#1 appears only one time'''
#-------------------------------------------------------------------------------------
#list slicing
print("Top 2 songs",playlist[0:2])
print("Last 2 songs",playlist[-2:])
print("Middle",playlist[2:3])

#-------------------------------------------------------------------------------------
#list iteration
for food in favourite_foods:
    print("All food",food)

song_map = dict(zip(playlist, artist))
only_zip=zip(playlist, artist)
print(only_zip)# 0x000001BF01F43A80>
print(song_map)#{'Shape of You': 'aravindh', 'Naa Ready': 'ganesh', 'Believer': 'Chandru', 'Tum Hi Ho': 'mosi'}

for song, singer in zip(playlist, artist):
    print(f"{song} - {singer}") 
'''Shape of You - aravindh
    Naa Ready - ganesh
    Believer - Chandru
    Tum Hi Ho - mosi'''

for song, singer in zip(playlist[1:3], artist[1:3]):
    print(f"{song} - {singer}")
''' Naa Ready - ganesh
    Believer - Chandru'''
#----------------------------------------------------------------------------------
#Check if Item is there in list
if "Dosa" in favourite_foods:
    print("Exist")

#need to replace a value in list
favourite_foods[1]="Shawarma"
print(favourite_foods)

mixed=["Aravind",170,80.1]
for a in mixed:
    print(a)
#------------------------------------------------------------------------------------
# To get position and values use enumerate
recent_locations = ["Home", "Airport", "Work", "Gym"]

for i,location in enumerate(recent_locations):
    print(f"location{i}:{location}")

'''location0:Home
    location1:Airport
    location2:Work
    location3:Gym'''