#order maintain---> does not insert value
my_tuple = ("apple","banana","cherry")
print(my_tuple)

#-------->> len
print(len(my_tuple))

#---------->> position
print(my_tuple[1]) # indexing maintain kore

this_tuple = ("apple","banana","cherry","cherry","orange","kiwi","mango")
print(this_tuple[2:5])

#tuple value change => create a list
x = ("apple","banana","cherry")
y = list(x)
print(y)

y[1] = "kiwi"

x = tuple(y)
print(x)

#---------->>> unpacking
fruits = ("apple","banana","cherry","strawberry","rasberry")

(green ,yellow,*red) = fruits
print(f"green={green}, yello={yellow}, red={red}")

#practice hackerrank
