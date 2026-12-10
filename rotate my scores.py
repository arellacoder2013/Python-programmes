scores = [10, 20, 30, 40, 50]

start = 0
end = len(scores) - 1

while start < end:
    scores[start], scores[end] = scores[end], scores[start]
    start += 1
    end -= 1

print("Reversed:", scores)


scores = [1, 2, 3, 4, 5, 6, 7, 8]
group_size = 3

i = 0

while i < len(scores):
    start = i
    end = min(i + group_size - 1, len(scores) - 1)

    while start < end:
        scores[start], scores[end] = scores[end], scores[start]
        start += 1
        end -= 1

    i += group_size

print("Group Reverse:", scores)


scores = [10, 20, 30, 40, 50]

first_score = scores[0]

for i in range(len(scores) - 1):
    scores[i] = scores[i + 1]

scores[-1] = first_score

print("Left Rotate by 1:", scores)


scores = [10, 20, 30, 40, 50, 60]
n = 2

n = n % len(scores)

for rotation in range(n):
    first_score = scores[0]

    for i in range(len(scores) - 1):
        scores[i] = scores[i + 1]

    scores[-1] = first_score

print("Left Rotate by n:", scores)


scores = [16, 17, 4, 3, 5, 2]
leaders = []

max_from_right = scores[-1]
leaders.append(max_from_right)

i = len(scores) - 2

while i >= 0:
    if scores[i] > max_from_right:
        max_from_right = scores[i]
        leaders.append(scores[i])

    i -= 1

leaders.reverse()

print("Leaders:", leaders)