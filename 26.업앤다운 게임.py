import random

ranking = []

while True:
    print("============")
    print("  UP & DOWN GAME ")
    print("============")
    print("1. 게임 시작 ")
    print("2. 랭킹 보기 ")
    print("3. 도움말 ")
    print("4. 관리자 모드 ")
    print("5. 게임 종료 ")
    print("============")

    menu = input("메뉴를 선택하세요 >> ")

    
    if menu == "1":
        print("[ 난이도를 선택하세요 ]")
        print("1. 쉬움 (1 ~ 50)")
        print("2. 보통 (1 ~ 100)")
        print("3. 어려움 (1 ~ 500)")
        
        try:
            level = int(input("번호 입력 >> "))
        except ValueError:
            print("숫자를 입력해주세요. 보통 모드로 시작합니다.")
            level = 2
  # 코드 줄이기 위해서 max 사용
        if level == 1:
            max_num, mode_name = 50, "쉬움"
        elif level == 3:
            max_num, mode_name = 500, "어려움"
        else:
            max_num, mode_name = 100, "보통"

        # [변수 초기화]
        target_num = random.randint(1, max_num)
        attempts = 0
        min_scope = 1
        max_scope = max_num
        used_odd_even = False
        used_half = False

        print(f"[{mode_name}] 1부터 {max_num} 사이의 숫자를 맞춰보세요!")
        print(" 힌트가 필요하면 숫자 대신 'hint'라고 입력하세요!")

        while True:
            # 1. 입력을 문자로 먼저 받습니다 (int로 바로 변환 X)
            user_input = input(f"\n{attempts + 1}번째 시도 >> ")

            # 2. 'hint'인지 먼저 검사
            if user_input == "hint":
                print(" --- 아이템 가방 ---")
                print(f"1. 홀수/짝수 확인 (사용가능: {not used_odd_even})")
                print(f"2. 범위 절반 줄이기 (사용가능: {not used_half})")
                print("3. 취소")
                
                item = input("아이템 선택 >> ")

                if item == "1":
                    if used_odd_even:
                        print("이미 사용한 아이템입니다.")
                    else:
                        if target_num % 2 == 0:
                            print(" 힌트: 정답은 [짝수]입니다.")
                        else:
                            print(" 힌트: 정답은 [홀수]입니다.")
                        used_odd_even = True

                elif item == "2":
                    if used_half:
                        print("이미 사용한 아이템입니다.")
                    else:
                        mid = (min_scope + max_scope) // 2
                        if target_num <= mid:
                            max_scope = mid
                        else:
                            min_scope = mid + 1
                        print(f" 범위를 절반으로 줄였습니다! 정답은 [{min_scope} ~ {max_scope}] 사이에 있습니다.")
                        used_half = True
                
                else:
                    print("취소합니다.")
                
                continue # 힌트만 보고 다시 위로 올라감 (숫자 체크 안 함)

            # 3. 힌트가 아니면 숫자로 변환 (여기서 에러나면 다시 입력받음)
            try:
                guess = int(user_input)
            except ValueError:
                print("숫자 또는 'hint'만 입력해주세요!")
                continue
            
            # 4. UP / DOWN 판별 
            attempts += 1 # 시도 횟수 증가

            if guess < target_num:
                print("UP!")
                # 범위 갱신 (힌트용)
                if guess >= min_scope:
                    min_scope = guess + 1
            
            elif guess > target_num:
                print("DOWN!")
                # 범위 갱신 (힌트용)
                if guess <= max_scope:
                    max_scope = guess - 1
            
            else:
                print(f" 정답입니다! {attempts}번 만에 맞추셨네요.")
                name = input("랭킹에 등록할 이름을 입력하세요: ")
                record = {"name": name, "count": attempts, "mode": mode_name}
                ranking.append(record)
                print(" 랭킹에 저장되었습니다.")
                break 
        
        # 게임 종료 후 재도전 여부
        retry = input("한 판 더 하시겠습니까? (Y/N) >> ").upper() 
        if retry == "N":
            print("메인 메뉴로 돌아갑니다.")
        elif retry == "Y":
            print("새로운 게임을 시작합니다!")
            continue # continue를 하면 게임 시작(while문) 처음으로 돌아감
        else:
            print("잘못된 입력입니다. 메인 메뉴로 이동합니다.")

    elif menu == "2":
        print("[  명예의 전당 TOP 5  ]")
        if len(ranking) == 0:
            print("아직 등록된 랭킹이 없습니다.")
        else:
            ranking.sort(key=lambda x: (x['count'], x['name']))
            top5 = ranking[:5]
            print(f"{'순위':<4} {'이름':<10} {'횟수':<6} {'난이도'}")
            print("-" * 30)
            for index, data in enumerate(top5):
                print(f"{index + 1}위  {data['name']:<10} {data['count']}회   ({data['mode']})")

   
    elif menu == "3":
        print("[ 도움말 ]")
        print("이 게임은, 컴퓨터가 난이도에 따라 설정된 숫자 범위 중 무작위로 번호를 설정하여 진행됩니다.")
        print("사용자는 무작위로 선정된 숫자를 찾아야합니다")
        print("숫자 입력 칸에 'hint'라고 입력하면 아이템을 사용할 수 있습니다.")
        print("시도 횟수가 적을수록 랭킹은 상위권에 위치가 됩니다.")


     #의도 : 관리자가 비밀번호를 통과해야 관리자 모드 접근 가능

    elif menu == "4":
        print(" 관리자 접근 모드 ]")
        pw = input("관리자 비밀번호 입력: ")
        
        if pw == "1234":
            print("--- 관리자 메뉴 ---")
            print("1. 랭킹 전체 초기화")
            print("2. 사용자 기록 삭제")
            
            admin_choice = input("작업 선택 >> ")

            if admin_choice == "1":
                check = input("정말 초기화하시겠습니까? (Y/N) >> ")
                if check.upper() == "Y":
                    ranking = []
                    print("초기화 완료.")
                else:
                    print("취소되었습니다.")
#, 사용자의 이름을 검색 못할 시 다시 검색하는 법

            elif admin_choice == "2":
                delete_name = input("삭제할 이름: ")
                before_count = len(ranking)
                ranking = [data for data in ranking if data['name'] != delete_name]
                if len(ranking) < before_count:
                    print(f"'{delete_name}'님의 기록을 삭제했습니다.")
                else:
                    print("해당 이름의 기록이 없습니다.")
            else:
                print("잘못된 선택입니다.")
        else:
            print("비밀번호 오류.")

    elif menu == "5":
        print("게임을 종료합니다. ")
        break 

    else:
        print("잘못된 입력입니다.")
    