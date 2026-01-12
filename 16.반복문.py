#반복문
""" for 변수 in 반복횟수/범위:
    명령블록1
    명령블록2
    명령블록3
 """
#숫자를 반환 받는 for문
for i in range(5): # 숫자만 쓸 경우 : 0부터 시작
    print(i)

#문자 자체를 반복하는 for문
for i in range(1,6): 
    print(f'{i}위 입니다.')

#range(start, end) -> end 값 직전까지 나옴

for i in range(3,6):
    print(i*100, end="")

for i in range(1,6,2): #(start, end, step)
    print(i)  #1 + step

for i in range(5,0,-1):
    print(i)


#3의 배수를 100까지만 출력하는 코드를 작성해보기
#1. step 사용한 3의 배수
for i in range(3,100,3):
    print(i)

#2. step 사용하지 않고, if를 사용한 3의 배수
for i in range(1,100):
    if i % 3 == 0:
        print(i)