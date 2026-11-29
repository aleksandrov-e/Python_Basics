n = int(input("Vuvedi N: "))

count1 = 0
count2 = 0
count3 = 0
count4 = 0
count5 = 0

for i in range(n):
    num = int(input("Vuvedi chislo: "))

    if num < 200:
        count1 += 1
    elif num < 400:
        count2 += 1
    elif num < 600:
        count3 += 1
    elif num < 800:
        count4 += 1
    else:
        count5 += 1

print("< 200:", format(count1 / n * 100, ".2f"), "%")
print("200-399:", format(count2 / n * 100, ".2f"), "%")
print("400-599:", format(count3 / n * 100, ".2f"), "%")
print("600-799:", format(count4 / n * 100, ".2f"), "%")
print(">= 800:", format(count5 / n * 100, ".2f"), "%")