from random import *
digits = "0123456789"
lowercase_letters = "abcdefghijklmnopqrstuvwxyz"
uppercase_letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
punctuation = "#$%&*+-=?@^_"
chars = ''

def generate_password(l, chars):
    return sample(chars, l)


amount = int(input("How many passwords do you want to generate? "))
length = int(input("How long do you want to generate? "))
is_digits = input("Включать ли цифры 0123456789? д - да, (любая кнопка) - нет ")
is_big_letters = input("Включать ли прописные буквы ABCDEFGHIJKLMNOPQRSTUVWXYZ? д - да, (любая кнопка) - нет ")
is_small_letters = input("Включать ли строчные буквы abcdefghijklmnopqrstuvwxyz? д - да, (любая кнопка) - нет ")
is_symbols = input("Включать ли символы !#$%&*+-=?@^_? д - да, (любая кнопка) - нет ")
is_exept = input("Исключать ли неоднозначные символы il1Lo0O? д - да, (любая кнопка) - нет")

if is_digits=="д":
    chars+=digits
if is_big_letters=="д":
    chars+=uppercase_letters
if is_small_letters=="д":
    chars+=lowercase_letters
if is_symbols=="д":
    chars+=punctuation
if is_exept=="д":
    for i in chars:
        if i in "il1Lo0O":
            chars = chars[:chars.find(i)] + chars[chars.find(i)+1:]

for i in range(amount):
    print(generate_password(length,chars))