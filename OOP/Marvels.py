"""
class Avenger:
    def fight(self):#->create a method within a class then must use-->Self 
        print("avenger is fighting!")

ironman = Avenger() #->>object
hulk = Avenger() #->>another object

ironman.fight()
hulk.fight()

"""
class Avenger:
    def introduice(self,name):
        print(f"i am {name}, and I protect the world!")
    def power(self,power):
        print(f"i have the power of {power}")

ironman = Avenger()
ironman.introduice("ali")
spiderman = Avenger()
spiderman.introduice("osman hadi")
spiderman.power("inqilab")

#----------->default constructor
class osmanhadi:
    def __init__(self):    #-->constructor
        self.name = "hadi"
        self.power = "coding"
    def introduce(self):   #-->method
        print(f"my name is {self.name}")

    def skill(self):
        print(f"my ability is {self.power}")

man = osmanhadi()
man.introduce()
man.skill()

#-------------->> parameter constructor
class osmanhadi:
    def __init__(self,name,power):
        self.name = name #constructor use everyone
        self.power = power

    def introduce(self):   #-->method
        print(f"my name is {self.name}")

    def skill(self):
        print(f"my ability is {self.power}")

man = osmanhadi("osman","inqilab")
man.introduce()
man.skill()

#----------->>understand self

class osmanhadi:
    def __init__(self,name,power):#only use self understand constructor
        self.name = name  
        self.power = power

    def introduce(self,mood):   #-->create a parameter mood
        print(f"my name is {self.name}.i am {mood}")#just use inside a function

    def skill(self):
        print(f"my ability is {self.power}")

man = osmanhadi("osman","inqilab")
man.introduce("sad")
man.skill()

#when i think class then
class villain:
    pass






