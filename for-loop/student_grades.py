n = int(input("Vuvedete N :"))
grade_sum = 0
count = 0
for i in range(1, n+1):
    grade = float(input("Vuvedete ocenka: "))
    grade_sum += grade
    
    if grade > 5.50:
      count += 1
    
print(f"Sreden uspeh {(grade_sum / n):.2f}")
print(f"Broi ocenki nad 5.50 {count}")
    
 