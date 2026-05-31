n, k = int(input()), int(input())
s = [i for i in range(1, n + 1)]
i = 0
while len(s)!=1:
    if i+k-1>len(s)-1:
        i = k - (len(s) - 1 - i) - 2
        while i>len(s)-1:
            i = i-len(s)
        del s[i]
    else:
        del s[i+k-1]
        i+=k-1
print(s[0])






