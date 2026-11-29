room_size = float(input())
price_paint = float(input())
price_work = float(input())
ceiling = input()

full_paint = room_size * price_paint
full_work_price = room_size * price_work

if ceiling == "yes":
    full_paint += full_paint * 0.30

total = full_paint + full_work_price
print(f"{total:.2f}")
