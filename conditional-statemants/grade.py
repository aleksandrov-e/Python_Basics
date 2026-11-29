grade = input()

match grade:
    case "Слаб":
        print(2)
    case "Среден":
        print(3)
    case "Добър":
        print(4)
    case "Много добър":
        print(5)
    case "Отличен":
        print(6)
    case _:
        print("Няма такава оценка")
        

