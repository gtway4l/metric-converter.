N = int(input("Enter the number betweeen 1 to 20: "))

while N < 1 or N> 20:
    print("print invalid. Try again.") 
    N = int(input("Enter the number betweeen 1 to 20: ")) 

# print the descending triangle
for row in range(N):
    for number in range(N, N - row -1,-1 ):
       print(number, end="") 
    print()