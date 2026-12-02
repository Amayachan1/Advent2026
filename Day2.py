day = '2'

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
waypoints = 'roygbv'

for program_id, program in enumerate(raw_input):
    distance_traveled = 0
    current_position = 'r'

    for instruction in program:
        # print(f"Current position is {current_position}")
        current_index = waypoints.index(current_position)
        next_index = waypoints.index(instruction)

        if current_index == next_index:
            diff = len(waypoints)
        elif current_index < next_index:
            diff = next_index - current_index
        elif current_index > next_index:
            diff = len(waypoints) + (next_index - current_index)

        # print(f'Traveled {diff} to {instruction}')
        distance_traveled += diff
        current_position = instruction

    print(f"Program {program_id} distance traveled is {distance_traveled}")

# Part 2 solution

for program_id, program in enumerate(raw_input):
    distance_traveled = 0
    current_position = 'r'

    if current_position in program:
        diff = program.count(current_position) * 6
        distance_traveled += diff
        # print(f'Traveled {diff} from {current_position} to {current_position}, distance {distance_traveled}')

    step = 5

    for waypoint in waypoints[:-6:-1]:
        if waypoint in program:
            distance_traveled += step
            # print(f'Traveled {step} from {current_position} to {waypoint}, distance {distance_traveled}')
            current_position = waypoint

            diff = (program.count(current_position)-1) * 6
            distance_traveled += diff
            # print(f'Traveled {diff} from {current_position} to {current_position}, distance {distance_traveled}')
            step = 5
        else:
            step -= 1

    print(f"Rearranged program {program_id} distance traveled is {distance_traveled}")