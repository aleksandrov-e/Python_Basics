n = int(input("Enter N: "))

numbers_sum = 0
biggest_num = None
smallest_num = None

even_number_count = 0
odd_number_count = 0

even_position_sum = 0
odd_position_sum = 0

count_100 = 0

for i in range(1, n + 1):
    num = int(input("Enter number: "))

   
    numbers_sum += num

    
    if biggest_num is None or num > biggest_num:
        biggest_num = num

    if smallest_num is None or num < smallest_num:
        smallest_num = num

    
    if num % 2 == 0:
        even_number_count += 1
    else:
        odd_number_count += 1


    if i % 2 == 0:
        even_position_sum += num
    else:
        odd_position_sum += num

  
    if num >= 100:
        count_100 += 1


average = numbers_sum / n

print(f"Sum: {numbers_sum}")
print(f"Average: {average:.2f}")
print(f"Biggest number: {biggest_num}")
print(f"Smallest number: {smallest_num}")
print(f"Even numbers count: {even_number_count}")
print(f"Odd numbers count: {odd_number_count}")
print(f"Sum on even positions: {even_position_sum}")
print(f"Sum on odd positions: {odd_position_sum}")
print(f"Numbers >= 100: {count_100}")