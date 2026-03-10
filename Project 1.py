#profile input
Name = input("what is your name: ") 
gender =input("Are you male or female?: ")
Birth_year =int(input("When were you born: "))
Current_year = 2026  
Age = Current_year - Birth_year
career =input("What is your dream job:  ")
location = input("What is your address:  ")

#profile output
print("   Hello!   ")
print("Name:",Name)
print("Gender:",gender)
print("Age:",Age,"years")
print("Address:",location)
print("Dream job:",career)

# condition
if Age >= 18:
   print("You can apply at Uncommon.org.")
elif Age < 18 :
   Years_left = 18- int(Age)
   print("You cannot apply this year, apply in ",Years_left ,"years time")

      
