#내장/외장 라이브러리

import random #내장 라이브러리
a = random.randint(1,100) #1~100까지 정수값 반환
# 업앤다운 게임 만들기
# 1을 누르면 시작
# 랜덤 값과 input 값 비교 후 맞추는 게임
#  값을 맞추면 "정답입니다! {}이었고, 시도횟수는 {}번이었습니다."
# 게임이 끝나면 -> 메뉴
# 3 번을 누르면 종료되는 게입

while True:
    x = int(input("게임을 시작하시겠습니까?(YES:1/NO:2) : "))
    if x == 1:
        print("게임을 시작하겠습니다.")
        random_num = random.randint(1,100)
        try_num = 0
        while True:
            try_num += 1
            n = int(input("1~100의 정수값을 입력해주세요. : "))            
            if n > random_num:
                print("더 낮은 값을 입력해주세요.")
            elif n < random_num:
                print("더 높은 값을 입력해주세요.")
            else:
                print(f"정답입니다! 답은 {random_num}이였고, 시도횟수는 {try_num}번입니다.")
                break
    elif x == 2:
        print("게임 종료")
        break