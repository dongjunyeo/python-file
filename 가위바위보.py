import random

while True:
    print("=============")
    print(" 가위 바위 보 대결 게임 ")
    print("=============")
    print("1. 게임 시작")
    print("2. 게임 종료")
    print("=============")

    menu = input("메뉴 선택 >> ")

  
    if menu == "1":
        print("[ 게임 모드를 선택하세요 ]")
        print("1. 단일 게임 ")
        print("2. 3판 2선게임 ")
        
        mode = input("모드 번호 입력 >> ")
        
        
        if mode == "1":
            print("단판 승부입니다.")
            
            while True:
                user_card = input("무엇을 내시겠습니까? (가위/바위/보) >> ")
                if user_card == "가위" or user_card == "바위" or user_card == "보":
                    break
                else:
                    print("잘못된 입력입니다.")

            # 컴퓨터 뽑기
            com_card = random.choice(["가위", "바위", "보"])
            print(f" 나: {user_card} vs 컴퓨터: {com_card}")

            # 승패 판정
            if user_card == com_card:
                print(" 무승부입니다!")
            elif (user_card == "가위" and com_card == "보") or \
                 (user_card == "바위" and com_card == "가위") or \
                 (user_card == "보" and com_card == "바위"):
                print(" 승리하셨습니다!")
            else:
                print(" 패배하셨습니다!")

        # ====================================================
        
        # ====================================================
        elif mode == "2":
            print("3판 2선승제를 시작합니다. (먼저 2번 이기면 승리)")
            
            my_score = 0
            com_score = 0

            
            while my_score < 2 and com_score < 2:
                print(f"[스코어] 나: {my_score} vs 컴퓨터: {com_score}")

                
                while True:
                    user_card = input("무엇을 내시겠습니까? (가위/바위/보) >> ")
                    if user_card == "가위" or user_card == "바위" or user_card == "보":
                        break
                    else:
                        print("잘못된 입력입니다.")

               
                com_card = random.choice(["가위", "바위", "보"])
                print(f" 나: {user_card} vs 컴퓨터: {com_card}")

                if user_card == com_card:
                    print(" 무승부입니다!")
                elif (user_card == "가위" and com_card == "보") or \
                     (user_card == "바위" and com_card == "가위") or \
                     (user_card == "보" and com_card == "바위"):
                    print(" 승리하셨습니다!")
                    my_score = my_score + 1 
                else:
                    print(" 패배하셨습니다!")
                    com_score = com_score + 1
            
            # 최종 결과 출력
            print("=============")
            if my_score == 2:
                print(f"최종 승리! (나 {my_score} : {com_score} 컴퓨터)")
            else:
                print(f"최종 패배... (나 {my_score} : {com_score} 컴퓨터)")

        # ====================================================

        else:
            print("잘못된 모드 번호입니다.")

    # 2. 게임 종료
    elif menu == "2":
        print("게임을 종료합니다.")
        break

    else:
        print("메뉴에 없는 번호입니다. 다시 입력해주세요.")




