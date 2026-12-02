print("2026 Day 1 Let's go!")

# Input parsing

raw_input = []

example = "Day1_example.csv"
input = "Day1_input.csv"

working_file = input

with open(working_file) as file:
  for line in file:
    stripped_line=line.strip('\n')
    raw_input.append(int(stripped_line))

print(raw_input)

# Count ID occurencies in a dict
container_ids = {}

for container in raw_input:
    if container in container_ids.keys():
        container_ids[container] += 1
    else:
       container_ids[container] = 1

containers_sorted_by_value = dict(sorted(container_ids.items(), 
                              key=lambda item: item[1], 
                              reverse=True)
)


print("Sorted containers:")
print(containers_sorted_by_value)

# Calculate the result

result = 1

for container_id in list(containers_sorted_by_value.keys())[:3]:
   print(f'{result}*{container_id}')
   result *= container_id

print(f"Part 1 result is {result}")

# Calculate the result (Part 2)

result2 = 1

for container_id in list(containers_sorted_by_value.keys())[-3:]:
   print(f'{result2}*{container_id}')
   result2 *= container_id

print(f"Part 2 result is {result2}")