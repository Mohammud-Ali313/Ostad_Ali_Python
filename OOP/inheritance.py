#--> single inheritance
class Father:
    def skills(self):
        print("i can do code in c++")
class Son(Father):
    pass

inno = Son()
inno.skills()


#---------->> hierarchical inheritance
class Mom:
    def cooking(self):
        print("cooking delicious Biriyani")

class Inno(Mom):
    pass

class Multi(Mom):
    pass

inno = Inno()
multi = Multi()
inno.cooking()
multi.cooking()

#----->>Multilevel Inheritance
class Grandpa:
    def advice(self):
        print("Never ignore bugs!")

class Father(Grandpa):
    def teach(self):
        print("Teaching java")
class Son(Father):
    pass

inno = Son()
inno.advice() 
inno.teach()

father = Father()
father.advice()
father.teach()

grandpa = Grandpa()
grandpa.advice() #just only advice

#--->> Multiple
class Mother:
    def discipline(self):
        print("Go to bed at 10 pm")

class UncleLogic:
    def math(self):
        print("soving equation...")

class Daugther(Mother,UncleLogic):
    pass

multi = Daugther()
multi.discipline()
multi.math()

#------->> method overloading
#---parameter does not fixed
#--same method different parameter use
class ReportCard:
    def mark(self,math=None,english=None):#default value asign
        if math is not None and english is not None:
            print(f"math:{math},english:{english}")
        elif math is not None:
            print(f"math:{math}")
        else:
            print("no mark given")

rc = ReportCard()
rc.mark(80,40)

#--------->>Method overriding
#----different class same method

class Father:
    def role(self):
        print("i am the boss")

class son(Father):
    def role(self):
        print("i run the show now")

s = son()
s.role()#-----first check self class





