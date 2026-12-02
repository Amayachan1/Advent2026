day = '2'

print(f"2026 Day {day} Let's go!")

# Input parsing

raw_input = []

example = f"Day{day}_example.csv"
input = f"Day{day}_input.csv"

working_file = example

with open(working_file) as file:
  for line in file:
    stripped_line=line.strip('\n')
    raw_input.append(stripped_line)

# Solution



# Calculate the result

result = 1

print(f"Part 1 result is {result}")

# Calculate the result (Part 2)

result2 = 1

print(f"Part 2 result is {result2}")