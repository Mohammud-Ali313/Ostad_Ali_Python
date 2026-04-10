#----------->>set-->>duplicate remove
thisset = {"apple","banana","cherry","apple",1,2,True}
print(thisset)  #-->>true missing because true = 1

#add orange
thisset.add("orange")
print(thisset)

#update
thisset = {"apple","banana","cherry","apple"}
thisset_two = {"apple",True,1,2}

thisset.update(thisset_two)
print(thisset) #but thisset two original

#-->update with list
mylist = ["kiwi","orange"]
thisset_two.update(mylist)
print(thisset_two)

#---->>remove
thisset_two.remove("kiwi")
print(thisset_two)

#----->pop
x = thisset_two.pop()
print(x)

#--------->> union
set1 = {"a","b","c","ali"}
set2 = {1,2,3,"ali"}
set3 = set1.union(set2)
print(set3)

#--------->>intersection
set4 = set1.intersection(set2)
print(set4) 

#--------->> difference
set5 = set1.difference(set2)
print(set5)

set6 = set2.difference(set1)
print(set6)
