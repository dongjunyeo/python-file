#while문을 사용해서
# 1 을 누르면 "게임 시작"
# 2 를 누르면 "게임 종료" -> while 종료됨


while True:
    n = int(input("값을 입력해주세요. : "))
    if n == 1:
        print("게임 시작")
        while True:
            n = int(input("값을 입력해주세요. : "))
            if n == 2:
                print("게임 종료")
                break
        break