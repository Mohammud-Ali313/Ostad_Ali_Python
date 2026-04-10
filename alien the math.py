import math

distance_to_home = 384400
gravity = 9.8
thrust_needed = math.sqrt(gravity * distance_to_home)
print("thrust needed:",thrust_needed)

height = 15
base_length = 10
angle_radius = math.atan(height/base_length)
angle_degre = math.degrees(angle_radius)

print("angle :",angle_degre)
print("angle :",round(angle_degre,2))
print("upper value :",math.ceil(angle_degre))
print("lower: ",math.floor(angle_degre))



 
 