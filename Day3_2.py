from tqdm import tqdm

day = '3'

print(f"2026 Day {day} Part 2 Let's go!")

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
for top_corner_tree in tqdm(map_coordinates_list):
    top_corner_x, top_corner_y = top_corner_tree
    for square_size in range(1, max_square_size):
        for rotation_shift in range(square_size):
            rotation_anti_shift = square_size - rotation_shift
            right_corner = (top_corner_x+rotation_anti_shift, top_corner_y+rotation_shift)
            bottom_corner = (top_corner_x+rotation_anti_shift-rotation_shift, top_corner_y+square_size)
            left_corner = (top_corner_x-rotation_shift, top_corner_y+rotation_anti_shift)
            if right_corner in map_coordinates_list and bottom_corner in map_coordinates_list and left_corner in map_coordinates_list:
                result += 1 

print(f"Part 2 result is {result}")