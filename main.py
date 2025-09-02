"""Главный модуль"""
from registration import registration

def main_logic():
    flag = True
    while flag:
        respons = input("Вы хотите зарегистрировать нового пользователя? Введите Да/Нет ")
        if respons.lower() in ["да", "yes", "д", "y"]:
            registration()
        elif respons.lower() in ["нет", "no", "н", "n"]:
            flag = False
            print("Спасибо,что воспользовались нашим сервисом, надеюсь вы довольны результатом")
        else:
            print("Уважаемый пользователь, прочтите инструкцию к ответу, вы ввели некорректное значение")

main_logic()