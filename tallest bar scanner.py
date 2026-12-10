prices = [100, 180, 260, 310, 40, 535, 695]

profit = 0

for i in range(1, len(prices)):
    if prices[i] > prices[i - 1]:
        gain = prices[i] - prices[i - 1]
        profit += gain
        print("Gain:", gain)

print("Maximum Profit:", profit)


heights = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
n = len(heights)

left_tallest = [0] * n
left_tallest[0] = heights[0]

for i in range(1, n):
    left_tallest[i] = max(left_tallest[i - 1], heights[i])

print("Left Tallest:", left_tallest)


right_tallest = [0] * n
right_tallest[n - 1] = heights[n - 1]

for i in range(n - 2, -1, -1):
    right_tallest[i] = max(right_tallest[i + 1], heights[i])

print("Right Tallest:", right_tallest)


water = 0

for i in range(n):
    small_bar = min(left_tallest[i], right_tallest[i])
    trapped = small_bar - heights[i]
    water += trapped

print("Total Rainwater:", water)