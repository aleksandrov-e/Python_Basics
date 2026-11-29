gender = input()
age = int(input())
card_type = input()
card_price = 0

match card_type:
    case "Monthly":
        if gender == "m":
            card_price = 40
        elif gender == "f":
            card_price = 35
    case "Yearly":
            if gender == "m":
                card_price = 380
            elif gender == "f":
                card_price = 340
    case "Student":
            if gender == "m":
                card_price = 25
            elif gender == "f":
                card_price = 20
    case _:
        print('We dont have this type of card!')

if age < 19:
  card_price -= card_price * 0.20
  
print(card_price)
