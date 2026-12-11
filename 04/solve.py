with open("input.txt", "r") as file:
    lines = [line.strip() for line in file]

instructions = 0

for current_line in lines:
    group_length = 1
    pattern = []
    nextgroup = True

    while nextgroup:
        nextgroup = False
        pattern = []
        
        for idx in range(len(current_line)):
            current_letter = current_line[idx]

            current_group = int(idx / group_length)
            pattern_idx = (idx % group_length)

            if pattern_idx >= len(pattern):
                # undiscovered, absorb
                pattern.append(current_letter)
            elif pattern[pattern_idx] == "?":
                # wildcard detected, absorb.
                pattern[pattern_idx] = current_letter
            elif current_letter == "?" or current_letter == pattern[pattern_idx]:
                # current_group is good, move to next.
                ...
            else:
                # move onto next group length
                group_length += 1
                nextgroup = True
                break

    instructions += len(pattern)

print(instructions)
