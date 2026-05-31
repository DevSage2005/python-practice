from random import *
right = 100
n = randint(1, right)
attempt = 1
print("Добро пожаловать в числовую угадайку")


def is_valid(n):
    if 1<=int(n)<=100:
        return True
    return False


while True:
    num = input("Введите число от 1 до {} включительно:".format(right))
    if not is_valid(num):
        print("А может быть все-таки введем целое число от 1 до 100?")
        continue
    num = int(num)

    if num<n:
        print("Ваше число меньше загаданного, попробуйте еще разок")
        attempt+=1
    elif num>n:
        print("Ваше число больше загаданного, попробуйте еще разок")
        attempt+=1
    else:
        print(f"Вы угадали, поздравляем! Количество попыток: {attempt}")
        print("Хотите езё сыграть? д - да, (любая кнопка) - нет")
        if input()=="д":
            print("Укажите верхнюю границу для генерации случайного числа:")
            right = int(input())
            n = randint(1, right)
            attempt = 1
        else:
            break
print("Спасибо, что играли в числовую угадайку. Еще увидимся...")