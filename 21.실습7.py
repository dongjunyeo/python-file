#중첩 for문
""" for dan in range(2,5):
    print(f"{dan}단")
    for num in range(1,10):
        print(f"{dan} x {num} = {dan*num}") """

#이중 for문 별찍기
top = int(input('몇 층 찍으실껀가요? : '))

for i in range(1,top+1):
    for n in range(1,i+1):
        print('*',end="")
    print()

print()

for i in range(top,0,-1):
    print(' '*(top-i), end= "")
    for n in range(i):
        print('*', end="")
    print()

print()

for i in range(top):
    print(' '*(top-i-1), end="")
    for n in range(1, i*2+2):
        print('*', end="")
    print()

print()