
class phone:
    def __init__(self,name,number):
        self.name = name
        self.number = number
    def info(self):
        for i in range(len(self.name)):
            print(f"Имя: {self.name[i]} | Номер: {self.number[i]}")
            
class Dophone(phone):
    def __init__(self, name, number):
        super().__init__(name, number)
    def add(self):
        number_of_contact = input("Введите номер контакта: ")
        name_of_contact = input("Введите имя контакта: ").capitalize()
        if len(number_of_contact) == 10 and number_of_contact.isdigit() == True and number_of_contact[0] == "0" and number_of_contact[1] != "0":
            with open("number_phone.txt", "a") as file:
                    file.write(number_of_contact + ' ')
            with open("name_phone.txt", "a") as file:
                    file.write(name_of_contact + ' ')
            print(f"{number_of_contact} именем {name_of_contact} успешно сохранён!")
            self.name.append(name_of_contact)
            self.number.append(number_of_contact)
        else:
            print("Ошибка в написании номера")
            print("\n")
    def find(self):
        findperson = input("Имя контакта: ").capitalize()
        if findperson in self.name:
            print("Контакт найден!")
            index = self.name.index(findperson)
            print(f"Имя: {self.name[index]} | Номер: {self.number[index]}")
        else:
            print(f"Контакт {findperson} не найден!")
    def delete(self):
        name_delete = input("Введите имя для удаления: ").capitalize()
        if name_delete in self.name:
            index = self.name.index(name_delete)
            self.name.pop(index)
            self.number.pop(index)
            print(f"контакт {name_delete} удалён!")
            
            with open("name_phone.txt", "w") as file:
                file.write(" ".join(self.name))

            with open("number_phone.txt", "w") as file:
                file.write(" ".join(self.number))
        else:
            print(f"Контакт {name_delete} не найден!")
            
    def edit(self):
        edit_contact = input("Введите имя контакта для изменения: ").capitalize()
        if edit_contact in self.name:
            index = self.name.index(edit_contact)
            print(f"Старые данные: {self.name[index]} | {self.number[index]}")
            
            new_name = input("Введите новое имя: ").capitalize()
            new_number = input("Введите новый номер: ")
            if len(new_number) == 10 and new_number.isdigit() == True and new_number[0] == '0' and new_number[1]!= '0':
                self.name[index] = new_name
                self.number[index] = new_number
                with open("name_phone.txt", "w") as file:
                    file.write(" ".join(self.name))
                with open("number_phone.txt", "w") as file:
                    file.write(" ".join(self.number))
                print("Контакт успешно изменён!")
            else:
                print("Ошибка в написании номера!")
        else:
            print(f"Контакт {edit_contact} не найден!")
with open("name_phone.txt", "r") as file:
        b = file.read().split()
with open("number_phone.txt", "r") as file:
        c = file.read().split()
        
mydophone = Dophone(b,c)
while True:
        try:
            print("\n")
            print("1. Добавить новый контакт")
            print("2. Просмотр контактов")
            print("3. Поиск контакта")
            print("4. Изменение контакта")
            print("5. Удаление контакта")
            print("6. Выход из программы")
            print("\n")
            first = int(input("Ваш выбор: "))
            if first == 6:
                print("До свидания!")
                break
            elif first == 1:
                mydophone.add()
            elif first == 2:
                mydophone.info()
            elif first == 3:
                mydophone.find()
            elif first == 4:
                mydophone.edit()
            elif first == 5:
                mydophone.delete()
            else:
                print("Такого пункта нет!")
        except ValueError:         
            print("Вводите только числа!")      

print("Какого вам приложение?")