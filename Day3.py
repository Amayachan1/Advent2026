day = '3'

print(f"2026 Day {day} Let's go!")

# Input parsing

raw_input = []

example = f"Day{day}_example.csv"
input = f"Day{day}_input.csv"

working_file = input

with open(working_file) as file:
  for line in file:
    stripped_line=line.strip('\n')
    raw_input.append(stripped_line)

# Solution

# Some stats

x_dimension = len(raw_input[0])
y_dimension = len(raw_input)
max_square_size = min(x_dimension, y_dimension)

# Turn map into coordinates
map_coordinates_list = []

for y in range(y_dimension):
  for x in range(x_dimension):
    if raw_input[y][x] == '#':
      map_coordinates_list.append((x,y))

result = 0

# Iterate over all square sizes
for square_size in range(1, max_square_size):
  for left_top_corner_y in range(y_dimension-square_size):
    for left_top_corner_x in range(x_dimension-square_size):
      if (left_top_corner_x, left_top_corner_y) in map_coordinates_list and (left_top_corner_x+square_size, left_top_corner_y) in map_coordinates_list and (left_top_corner_x+square_size, left_top_corner_y+square_size) in map_coordinates_list and (left_top_corner_x, left_top_corner_y+square_size) in map_coordinates_list:
        result += 1 

print(f"Part 1 result is {result}")

# Calculate the result (Part 2)

result2 = 1

print(f"Part 2 result is {result2}")