
def format_number(number, code):
    return format(number, code)

result = format_number(145, 'o')
print("Formatted result:", result)


radius = 84
 
pi = 3.14

area = pi * (radius ** 2)

water_per_sq_meter = 1.4

total_water = area * water_per_sq_meter

print("Total water in the pond (liters):", int(total_water))

distance = 490

time_minutes = 7

time_seconds = time_minutes * 60

speed = distance / time_seconds

print("Speed (m/s):", int(speed))
