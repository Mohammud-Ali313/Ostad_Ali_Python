#how to variable private

class Family:
    def __init__(self):
        self.secret_fund = 5000
    def get_fund(self):
        return self.secret_fund
dad = Family()
print(dad.secret_fund)

#--->> now private
class Family:
    def __init__(self):
        self.__secret_fund = 5000 #underscore means private
    def get_fund(self):
        return self.__secret_fund
dad = Family()
# print(dad.__secret_fund) #error
print(dad.get_fund())


