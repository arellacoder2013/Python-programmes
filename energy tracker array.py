energy_levels = [4, -6, 3, 5, -2, 7, -8, 4]

print("Energy Levels:", energy_levels)

running_sum = 0
max_so_far = energy_levels[0]

for energy in energy_levels:
    running_sum += energy

    if running_sum > max_so_far:
        max_so_far = running_sum

    if running_sum < 0:
        running_sum = 0

print("Maximum Subarray Sum:", max_so_far)