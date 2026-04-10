#same method use many class but access create a function.
#reduces obj create
class Role:
    def act(self):
        pass

class Cook(Role):
    def act(self):
        print("cooking dinner")

class Doctor(Role):
    def act(self):
        print("prescribing medicine")

def daily_roles(r):
    r.act()

daily_roles(Doctor())
daily_roles(Cook())

#fastAPI,flask,django 
#now we learn fastAPI