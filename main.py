str_search = str(input("Введите строку для поиска: "))
filename = "text.txt"
count = 0
search = []
with open(filename,"r", encoding ="utf-8") as file:
    for line in file:
        if str_search in line:
            search.append(line.strip)
            count+=1
if count ==0:
    print("Подстроки нет")  
else:
    print("Найденные строки: ")    
    print("\n".join(sorted(search)))          
            