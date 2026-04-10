snacks = ["chip","soda","cake"]
print(snacks)
#enter new value append
snacks.append("cookies")
print(snacks)
#--->soda remove 
snacks.remove("soda")
print(snacks)
#------>sort-->alphabetical order
snacks.sort()
print("snacks in alphabetical order",snacks)
#------->index
print("first namem :",snacks[0])
print("last item :",snacks[-1])

#------->len
print("len =",len(snacks))

# cerate a new list
snacks = ["chips","ake","soda","pizza"]
#now i remove soda and append juice
snacks[2] = "juice"
print(snacks) 

#insertion specific index
snacks.insert(1,"cookies")
print(snacks)
# if i delete index
del snacks[4]
print(snacks)

#take out last sancks
snacks.pop()
print(snacks)

#when i list clear
snacks.clear()
print(snacks)

#every girl bring two party bags(2d array)
part_bags = [
    ["chips","cookies"], 
    ["cake","juice"],
    ["soda","pizza"]
]
# print(part_bags)

# for bag in part_bags:#each girl
#     print(bag)

# for bag in part_bags:
#     for item in bag:
#         print(item)

#--------.>>>>condition 2nd loop with break 
index = 0

for bag in part_bags:
    index = index + 1
    if index == 2:
        break #check continue
    for item in bag:
        print(item)

#-----.home work practice  continue
