event = input("Вы хотите зашифровать или дешифровать? зашифровать - р, дешифровать - д")
language = input("Введите язык текста, en=Английски, ru=Русский:")

lan_big, lan_small = [], []
if language == "en":
    lan_big = [c for c in range(ord('A'), ord('Z') + 1)]
    lan_small = [c for c in range(ord('a'), ord('z') + 1)]
elif language == "ru":
    lan_big = [c for c in range(ord('А'), ord('Я') + 1)]
    lan_small = [c for c in range(ord('а'), ord('я') + 1)]



text = input("Введите текст:")
s = text.split()
step = len([k for k in s[0] if ord(k) in lan_big+lan_small])





def encrypt_decrypt(event, step, txt):
    s = txt.split()
    count=1

    if event == "д":
        step = -1 * step

    for i in range(len(txt)):
        if ord(txt[i]) in lan_big + lan_small:
            if txt[i].isupper():
                while ord(txt[i]) + step not in lan_big:
                    if step < 0:
                        k = chr(lan_big[-1] + (step + (ord(txt[i]) - lan_big[0] + 1)))
                        txt = txt[:i] + k + txt[i + 1:]
                        break
                    else:
                        k = chr(lan_big[0] + (step - (lan_big[-1] - ord(txt[i]) + 1)))
                        txt = txt[:i] + k + txt[i + 1:]
                        break
                else:
                    k = chr(ord(txt[i]) + step)
                    txt = txt[:i] + k + txt[i + 1:]
            else:
                while ord(txt[i]) + step not in lan_small:
                    if step < 0:
                        k = chr(lan_small[-1] + (step + (ord(txt[i]) - lan_small[0] + 1)))
                        txt = txt[:i] + k + txt[i + 1:]
                        break
                    else:
                        k = chr(lan_small[0] + (step - (lan_small[-1] - ord(txt[i]) + 1)))
                        txt = txt[:i] + k + txt[i + 1:]
                        break
                else:
                    k = chr(ord(txt[i]) + step)
                    txt = txt[:i] + k + txt[i + 1:]


    return txt


print(encrypt_decrypt(event, step, text))


# Jgnnq Oa Htkgpf
