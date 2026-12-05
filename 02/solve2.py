with open("input.txt", "r") as file:
    instructions = file.read().strip()

waypoints = "roygbv"

current = "r"
distance = 0

instructions_list = list(instructions)

while len(instructions_list) != 0:
    for i in range(len(waypoints), 0, -1):
        curr_index = waypoints.find(current)
        waypoint_index = (curr_index + i) % len(waypoints)

        try:
            instruction_index = instructions_list.index(str(waypoints[waypoint_index]))
            instruction = instructions_list.pop(instruction_index)
            curr_distance = (waypoint_index - curr_index ) % len(waypoints)
            if curr_distance > 0:
                distance += curr_distance
            else:
                distance += len(waypoints)

            current = instruction
            break
        except ValueError:
            continue

print(distance)