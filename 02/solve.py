with open("input.txt", "r") as file:
    instructions = file.read().strip()

waypoints = "roygbv"

current = "r"
distance = 0
for instruction in instructions:
    curr_index = waypoints.find(current)
    instruction_index = waypoints.find(instruction)

    curr_distance = (instruction_index - curr_index ) % len(waypoints)
    if curr_distance > 0:
        distance += curr_distance
    else:
        distance += len(waypoints)

    current = instruction

print(distance)