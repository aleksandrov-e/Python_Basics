cake_width = int(input())
cake_length = int(input())

cake_slices = cake_width * cake_length

taken_slices = input()

while taken_slices != "STOP":
    cake_slices -= int(taken_slices)

    if cake_slices <= 0:
        print(f"No more cake left! You need {abs(cake_slices)} pieces more.")
        break

    taken_slices = input()

else:
    print(f"{cake_slices} pieces are left.")