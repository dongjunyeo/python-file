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
        # [초기화] 힌트 기능을 위한 변수들
        target_num = random.randint(1, max_num)
        attempts = 0
        
        min_scope = 1          # 현재 최솟값 범위
        max_scope = max_num    # 현재 최댓값 범위
        used_odd_even = False  # 홀짝 힌트 사용 여부
        used_half = False      # 반토막 힌트 사용 여부

        print(f"[{mode_name}] 1부터 {max_num} 사이의 숫자를 맞춰보세요!")
        print(" 힌트가 필요하면'hint'라고 입력하세요")

        while True:
            # 1. 입력을 문자로 먼저 받습니다. (바로 int로 바꾸지 않음)
            user_input = input(f"{attempts + 1}번째 시도 >> ")

            # 2. 'hint'인지 먼저 검사합니다.
            if user_input == "hint":
                print("--- 아이템  ---")
                print(f"1. 홀수/짝수 확인 (사용가능: {not used_odd_even})")
                print(f"2. 범위 절반 줄이기 (사용가능: {not used_half})")
                print("3. 취소")
                
                item_choice = input("아이템 선택 >> ")

                if item_choice == "1":
                    if used_odd_even:
                        print("이미 사용한 아이템입니다.")
                    else:
                        if target_num % 2 == 0:
                            print(" 힌트: 정답은 [짝수]입니다.")
                        else:
                            print(" 힌트: 정답은 [홀수]입니다.")
                        used_odd_even = True

                elif item_choice == "2":
                    if used_half:
                        print("이미 사용한 아이템입니다.")
                    else:
                        # 중간값 계산해서 범위 줄이기
                        mid = (min_scope + max_scope) // 2
                        if target_num <= mid:
                            max_scope = mid
                        else:
                            min_scope = mid + 1
                        print(f" 범위를 절반으로 줄였습니다 정답은 [{min_scope} ~ {max_scope}] 사이에 있습니다.")
                        used_half = True
                
                else:
                    print("아이템 사용을 취소합니다.")
                
                continue # 힌트만 보고 다시 입력받으러 위로 올라감 (시도 횟수 증가 X)

            # 3. 'hint'가 아니면 숫자로 변환합니다.
            try:
                guess = int(user_input)
            except ValueError:
                print("숫자 또는 'hint'만 입력해주세요!")
                continue
    
     

    elif menu == "2":
        print(" 명예의 전당 TOP 5 ")
        if len(ranking) == 0:
            print("아직 등록된 랭킹이 없습니다.")
        else:
            ranking.sort(key=lambda x: (x['count'], x['name']))

           
            top5 = ranking[:5]

            print(f"{'순위':<4} {'이름':<10} {'횟수':<6} {'난이도'}")
            print("----------")
            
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
        print("[  관리자 접근 모드 ]")
        pw = input("관리자 비밀번호 입력: ")
        
        if pw == "1234":
            print("--- 관리자 메뉴 ---")
            print("1. 랭킹 전체 초기화")
            print("2. 사용자 기록 삭제")
    
            
            admin_choice = input("작업 선택 >> ")


            if admin_choice == "1":
                check = input("정말 모든 기록을 지우시겠습니까? (Y/N) >> ")
                if check.upper() == "Y":
                    ranking = []
                    print(" 모든 데이터가 초기화되었습니다.")
                else:
                    print("취소되었습니다.")
#, 사용자의 이름을 검색 못할 시 다시 검색하는 법
            elif admin_choice == "2":
                delete_name = input("삭제할 사용자의 이름을 입력하세요: ")
                
                before_count = len(ranking)
                
                ranking = [data for data in ranking if data['name'] != delete_name]
                
                after_count = len(ranking)
                
                if before_count > after_count:
                    print(f" '{delete_name}'님의 기록 {before_count - after_count}개를 삭제했습니다.")
                else:
                    print(f"'{delete_name}'라는 이름의 기록을 찾을 수 없습니다.")
                    print("사용자 이름을 랭킹 보기에서 확인 후 다시 입력 해주세요.")
            else:
                print("잘못된 선택입니다.")
        else:
            print(" 비밀번호가 틀렸습니다! 접근 거부.")

    elif menu == "5":
        print("게임을 종료합니다.모든 기록 및 데이터가 종료됩니다. ")
        break 
    else:
        print("잘못된 입력입니다. 다시 선택해주세요.")

        while True:
            target_num = random.randint(1, max_num)
            attempts = 0
            print(f" [{mode_name}] 1부터 {max_num} 사이의 숫자를 맞춰보세요!")

            
    while True:
                try:
                    guess = int(input(f"{attempts + 1}번째 시도 >> "))
                except ValueError:
                    print("숫자만 입력해주세요!")
                    continue
                
                attempts += 1

                if guess < target_num:
                    print("UP! ")
                elif guess > target_num:
                    print("DOWN! ")
                else:
                    print(f" 정답입니다! {attempts}번 만에 맞추셨네요.")
                    name = input("랭킹에 등록할 이름을 입력하세요: ")
                    record = {"name": name, "count": attempts, "mode": mode_name}
                    ranking.append(record)
                    print("랭킹에 저장되었습니다.")
                    break 
            
            
            retry = input(" 한 판 더 하시겠습니까? (Y/N) >> ").upper() 
            if retry == "N":
                print("메인 메뉴로 돌아갑니다.")
                break 
            elif retry == "Y":
                print("새로운 게임을 시작합니다!")
                continue 
            else:
                print("잘못된 입력입니다. 메인 메뉴로 이동합니다.")
 
         

