#반복문과 조건문 결합
num = 1
while num <= 10:
    if num % 2 == 0:
        print(num)
    num +=1

for i in range(10):
    if i == 4:
        print(f"{i}를 찾았어요!")