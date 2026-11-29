book = input()
checked_books = 0

search = input()

while search != "No More Books":
    
    if search == book:
      print(f"You found ur book u checked {checked_books} books and found it!")
      break
    
    checked_books += 1
    search = input()
    
else:
    print("The book you search is not here!")
    print(f"You checked {checked_books} books.")
  
    