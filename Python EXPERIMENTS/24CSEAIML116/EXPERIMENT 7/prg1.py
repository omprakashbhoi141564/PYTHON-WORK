m = int(input("Enter the starting number (m): "))
n = int(input("Enter the ending number (n): "))

numbers = []
for i in range(m, n + 1):
    numbers.append(i)

total_sum = sum(numbers)
average = total_sum / len(numbers)
largest = max(numbers)
smallest = min(numbers)

filtered_list = []
for num in numbers:
    if num % 3 != 0:
        filtered_list.append(num)

print("List of numbers:", numbers)
print("Sum:", total_sum)
print("Average:", average)
print("Largest number:", largest)
print("Smallest number:", smallest)
print("List excluding numbers divisible by 3:", filtered_list)