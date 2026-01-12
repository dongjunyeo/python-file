import random

ranking = []

# ====================================================
# [역할 1] 입력 담당 (Input) - ask_input
# : 사용자에게 질문을 던지고 대답을 받아오는 역할만 전문으로 함
# ====================================================
def ask_input(prompt):
    """
    메시지(prompt)를 띄우고 사용자 입력을 받음.
    'menu'를 입력하면 즉시 감지하여 특수 신호를 보냄.
    """
    user_in = input(f"{prompt} >> ")
    if user_in == "menu":
        return "MENU_SIGNAL"  # 메뉴로 돌아가라는 신호
    return user_in

# ====================================================
# [역할 2] 메뉴 출력 담당 (Menu View)
# : 메뉴판을 보여주는 역할만 함
# ====================================================
def print_menu():
    print("\n" + "="*30)
    print("   🔢 UP & DOWN GAME 🔢")
    print("="*30)
    print("1. 게임 시작 (game)")
    print("2. 랭킹 보기")
    print("3. 도움말")
    print("4. 관리자 모드")
    print("5. 게임 종료")
    print("="*30)

# ====================================================
# [역할 3] 게임 로직 담당 (Game Logic)
# : 실제 게임 계산과 진행만 담당 (입력은 ask_input에게 시킴)
# ====================================================
def play_game():
    print("\n[ 난이도를 선택하세요 ] (1:쉬움, 2:보통, 3:어려움)")
    
    # 입력은 ask_input 함수에게 부탁함
    level_val = ask_input("번호 입력")
    if level_val == "MENU_SIGNAL": return # 메뉴 신호오면 종료

    # 난이도 설정
    if level_val == "1":
        max_num, mode_name = 50, "쉬움"
    elif level_val == "3":
        max_num, mode_name = 500, "어려움"
    else:
        max_num, mode_name = 100, "보통"

    # 게임 루프
    while True:
        target = random.randint(1, max_num)
        attempts = 0
        min_s, max_s = 1, max_num
        
        print(f"\n[{mode_name}] 1 ~ {max_num} 맞춰보세요! (hint 사용가능)")

        while True:
            # 여기도 입력은 ask_input에게 맡김
            guess_str = ask_input(f"{attempts+1}번째 시도")
            
            # 1. 메뉴 복귀 신호 체크
            if guess_str == "MENU_SIGNAL":
                print("메인으로 돌아갑니다.")
                return

            # 2. 힌트 체크
            if guess_str == "hint":
                print(f"💡 힌트: {min_s} ~ {max_s} 사이에 있고, 정답은 {'짝수' if target%2==0 else '홀수'}입니다.")
                continue

            # 3. 숫자 변환 및 게임 판정
            try:
                guess = int(guess_str)
            except ValueError:
                print("숫자나 명령어만 입력하세요.")
                continue

            attempts += 1
            
            if guess < target:
                print("UP! 🔺")
                if guess >= min_s: min_s = guess + 1
            elif guess > target:
                print("DOWN! 🔻")
                if guess <= max_s: max_s = guess - 1
            else:
                print(f"🎉 정답! {attempts}번만에 성공.")
                # 랭킹 등록
                name = ask_input("이름 입력")
                ranking.append({"name": name, "count": attempts, "mode": mode_name})
                break
        
        # 재도전 의사 묻기
        retry = ask_input("한 판 더? (Y/N)")
        if retry == "MENU_SIGNAL" or retry.upper() == "N":
            break
        print("새 게임 시작!")

# ====================================================
# [역할 4] 랭킹 담당
# ====================================================
def show_ranking():
    print("\n[ TOP 5 랭킹 ]")
    ranking.sort(key=lambda x: (x['count'], x['name']))
    for i, d in enumerate(ranking[:5]):
        print(f"{i+1}위 {d['name']} ({d['count']}회/{d['mode']})")

# ====================================================
# [역할 5] 메인 컨트롤러 (Main)
# : 프로그램의 시작점. 전체 흐름을 지휘함.
# ====================================================
def main():
    while True:
        print_menu() # 메뉴판 보여줘
        
        choice = ask_input("메뉴 선택") # 입력 받아와
        
        if choice == "1" or choice == "game":
            play_game() # 게임 실행해
            
        elif choice == "2":
            show_ranking() # 랭킹 보여줘
            
        elif choice == "3":
            print("[도움말] 1~5번 메뉴를 선택하세요. 'menu' 입력시 뒤로가기.")
            
        elif choice == "4":
            pw = ask_input("비밀번호")
            if pw == "1234":
                print("관리자 모드: (기능 생략 - 초기화 등)")
                # 필요하면 여기에 관리자 함수 호출
            
        elif choice == "5":
            print("종료합니다.")
            break
            
        elif choice == "MENU_SIGNAL":
            continue # 이미 메뉴인데 menu 치면 그냥 무시
            
        else:
            print("잘못된 입력입니다.")

# ====================================================
# 프로그램 실행
# ====================================================
# 이 파일이 직접 실행될 때만 main()을 호출해라 (파이썬 관습)
if __name__ == "__main__":
    main()