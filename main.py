# Take input from user
n = int(input("How many numbers? "))

total = 0

for i in range(n):
    num = float(input("Enter number: "))
    total += num

average = total / n

print("Average is:", average)