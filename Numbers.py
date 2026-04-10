x = 1 #int
y = 2.8 # float
z = 1j #complex number

print(z)

x = 12343678876532345
y = 987756341234448
print(x - y)
print(x * y)

#---------scientific number
x = 35e3
y = 35E3
z = -87e100
print(f"x={x},y={y},z={z}")

#-------------complex number
x = 1
y = 1j
print(x + y)
#----------.convert
x = 720
print(x)
x = float(x)
print(x)

#------------>complex

x = complex(x)
print(x)

#----otp generate ------->
import random
print(random.randrange(1000,9999))