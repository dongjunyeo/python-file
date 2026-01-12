#for문은 무조건 1개만/ input("몇 층 찍으실껀가요?")
top = int(input('몇 층 찍으실껀가요? : '))

for i in range(1,top+1):
    print('*'*i)

for i in range(top):
    print(' '*i + '*'*(top-i))

for i in range(top):
    print(' '*(top-i-1) + '*'*(i*2+1))

for i in range(top, 0, -1):
    print('*'*i)

for i in range(top, 0, -1):
    print(' '*(top-i) + '*'*i)

for i in range(top):
    print('*'*(top-i) + ' '*(i*2) + '*'*(top-i))
    