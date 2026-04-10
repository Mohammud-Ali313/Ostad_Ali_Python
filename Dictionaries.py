"""
website design kortecn sei web ta backender sathe 
communicate kore. web site thake data kivabe python a asbe 
and python thaika kivabe data website a jabe.
adventage = faster
"""
#store guest information
guest = {
    #name=key , rony=value
    'name': 'Rony', 
    'age' : 25,
    'favourite_snack': 'cake'

}
print(guest)

print(guest['name']) # use f string
print(guest['age'])

# now add guest phone number
guest["phone"] = "01331566698"
print(guest)

"""
#age remove
guest.pop('age')
print(guest)

#dictionary te kno indexing nai
del guest['phone'] # same as pop
print(guest)
"""
#clear
# guest.clear()
# print(guest)

# when i use loop(use key,value)
for key,value in guest.items():
    #print(key)#value 
    print(f"{key}: {value}")

#-------------------->>
party_guests = {
    "guest1":{"name": "tithi","favourite_snack": "chocolet"},
    "guest2":{"name": "nasif","favourite_snack": "Pizza"}

}
print(party_guests)

print(party_guests['guest2']['favourite_snack'])

for guest_id, details in party_guests.items():
    print(guest_id,"->",details['name'], " love ",details['favourite_snack'])
    