space_width = int(input())
space_length = int(input())
space_heigth = int(input())
space = space_heigth * space_width * space_length
box_size = input()

while box_size != "Done":
    space -= int(box_size)
    if space <= 0:
      print(f"No more free space! You need {abs(space)} Cubic meters more.")
      break
    box_size = input()
    
else:
    print(f"{space} cubic meters left")
    
    

