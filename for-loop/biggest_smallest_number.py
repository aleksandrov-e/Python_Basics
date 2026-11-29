n = int(input("Vuvedete n: "))
num = int(input("Vuvedete chislo: "))

max_num = num
min_num = num

for item in range(1,n):
    num = int(input("Vuvedete chislo: "))
    
    if num > max_num:
      max_num = num
    if num < min_num:
      min_num = num
      
print("Nai-golqmoto chislo e:", max_num)
print("Nai-malkoto chislo e:", min_num)
 