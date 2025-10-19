# Activity 1
for i in range (1, 11):
    print(f"23 * {i} = {23 * i}")

# Activity 2
n = int(input("Enter the numbers of rows : "))

for i in range (1, n+1):
    
    for j in range(i):
        print("*", end=' ')
    
    print()

# Acitvity 3
total_sum = sum(range(1,11))
print(f"The first 10 natural number are : {total_sum}")
