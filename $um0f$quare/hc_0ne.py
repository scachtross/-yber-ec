# A program that computes the sum of square  of the numbers from 1 to n
n = int(input("The sum of the squares of the numbers between 1 to? "))

# program one (basic)
total_sum_one = 0
last_index = n + 1
for i in range(1,last_index):
    square = i * i
    total_sum_one += square 

print(f"The sum of the squares of the numbers between 1 to {n} is {total_sum_one}")

# program two (intermediate)- Using list comprehension
total_sum_two = sum([x**2 for x in range(1, last_index)])
print(f"The sum of the squares of the numbers between 1 to {n} is {total_sum_two}")

# program three (hack)
total_sum_three = int((n*(n+1)*(2*n+1))/6)
print(f"The sum of the squares of the numbers between 1 to {n} is {total_sum_three}")
