distance_to_home = 38440
fuel_efficiency = 0.5

fuel_needed = distance_to_home *fuel_efficiency
print("fuel needed: ",fuel_needed," litter")

chocolate = 3
sprinkle  = 2
price_choco = 5
price_sprinkle = 6
total_cost = chocolate * price_choco + sprinkle * price_sprinkle
print("total cost: ", total_cost)

tax = total_cost * 0.10
final_cost = total_cost + tax
print(final_cost)

#---------->division multiple add subtract
result = 100 - 20 / 4 * 5
print(result)
#-------------->
total_slices = 8
aliens = 3
slices_per_aliens = total_slices/ aliens
print("each aliens gets:",slices_per_aliens)

full_slices = total_slices//aliens # mood
print("full slices :",full_slices)

leftovers = total_slices % aliens
print("left_over :",leftovers)

#----->** power
base = 3
exponent = 4

print(base ** exponent)
print(pow(base,exponent))