n = int(input("Vuvedete N: "))

even_postion_sum = 0
odd_postion_sum = 0

for i in range(1, n + 1):
    num = int(input("Vuvedete chislo: "))

    if i % 2 == 0:
        even_postion_sum += num
    else:
        odd_postion_sum += num

print(even_postion_sum)
print(odd_postion_sum)