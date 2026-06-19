import phonenumbers
from phonenumbers import geocoder, carrier, timezone 

print("x" * 50)
Enter_num = input("Please Enter a Phone Number: ")
# create phonenumbers object
Phone_num = phonenumbers.parse(Enter_num, None)
# Phone_num = phonenumbers.parse(Enter_num, "EG")

print(Phone_num)

# you might want to get some information about the location that corresponds to a phone number.
print(geocoder.description_for_number(Phone_num, "en"))

# for mobile numbers in some countries
# you can also find out information about which carrier originally owned a phone number.
print(carrier.name_for_number(Phone_num, "en"))

# you might also be able to retrieve a list of time zone that the number potentially belongs to.
print(timezone.time_zones_for_number(Phone_num)) 