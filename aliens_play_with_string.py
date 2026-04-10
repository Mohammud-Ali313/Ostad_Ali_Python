tweet = "hello earth,sunny here reporting from sector 9" 

print("start of tweet:",tweet[0:5])

print("start of tweet:",tweet[:5])

print("end of tweet:",tweet[-7:])

print("length of tweet:",len(tweet))

messy = "visit##earth!!! it is s#oooo!!! green"
cleaned_text = messy.replace("#"," ")
print(cleaned_text)
print(cleaned_text.upper())
print(cleaned_text.lower())
print(cleaned_text.capitalize())

#--------------.
plannet = "earth"
temperature =str(22.56789)
weather = "mild"
# report = "planet " + plannet + ", Temp: " + temperature + ", weather: " +weather
# print(report)
report = f"planet {plannet}, temp {temperature}, weather {weather}"
print(report)

#---------->
mass = 73.4578
print(f"mass {mass:.2f}kg")#: means string

#---------->
text = "my name is mohammud ali"
words = text.split()
print(words)