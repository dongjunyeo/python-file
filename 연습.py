import random
import os

# ==========================================
# [강사님 코드 영역]: 파일 불러오기 및 초기화
# ==========================================
filename = "ranking.txt"

# 1) 파일 없으면 생성
if not os.path.exists(filename):
    f = open(filename, "w", encoding="utf-8")
    f.close()

# 2) 파일에서 랭킹 불러오기
ranking = []

f = open(filename, "r", encoding="utf-8")
lines = f.readlines()
f.close()

for line in lines:
    line = line.strip()
    if line == "":
        continue

    # 예시 라인: "횟수:3,이름:홍길동,난이도:어려움"
    parts = line.split(",")   
    
    if len(parts) < 2:
        continue

    try:
        # [수정됨] ":"을 기준으로 잘라서 뒤에 있는 값만 가져옵니다.
        # parts[0] -> "횟수:3"  => split(":")[1] => "3"
        tries_str = parts[0].split(":")[1].strip()
        name = parts[1].split(":")[1].strip()
        
        if len(parts) >= 3:
            mode = parts[2].split(":")[1].strip()
        else:
            mode = "보통"

        if tries_str.isdigit():
            tries = int(tries_str)
            ranking.append([tries, name, mode]) 
            
    except IndexError:
        # 파일 형식이 꼬였을 경우 건너뜀
        continue

# ==========================================
# [기능 추가]: 파일 저장 함수
# ==========================================
def save_ranking():
    """
    파일에 사람이 보기 편하게 라벨을 붙여서 저장합니다.
    형식: 횟수:N,이름:OOO,난이도:XXX
    """
    f = open(filename, "w", encoding="utf-8")
    for data in ranking:
        # data = [횟수, 이름, 난이도]
        # [요청하신 부분] 각각 어떤 값인지 한글로 라벨을 붙였습니다.
        f.write(f"횟수:{data[0]},이름:{data[1]},난이도:{data[2]}\n")
    f.close()

# ==========================================
# [기존 게임 로직] (변경 없음)
# ==========================================
def get_clean_input(prompt, lower=True):
    user_in = input(f"{prompt} >> ").strip()
    if lower:
        return user_in.lower()
    return user_in

def game_start():
    print("="*40)
    print(f"{'UP & DOWN GAME':^40}") 
    print("="*40)
    print(" 1. 게임 시작 (game)")
    print(" 2. 랭킹 보기")
    print(" 3. 도움말")
    print(" 4. 관리자 모드")
    print(" 5. 게임 종료")
    print("-" * 40)
    return get_clean_input("메뉴를 선택하세요")

def play_game():
    print("[ 난이도를 선택하세요 ]")
    print(" 1. 쉬움 (1 ~ 50)")
    print(" 2. 보통 (1 ~ 100)")
    print(" 3. 어려움 (1 ~ 500)")
    
    choice = get_clean_input("번호 입력 (취소: menu)")
    if choice == "menu": return 
    
    if choice.isdigit():
        level = int(choice)
    else:
        print(" 잘못된 입력입니다. 기본값(보통)으로 시작합니다.")
        level = 2

    if level == 1: 
        max_num = 50
        mode_name = "쉬움"
    elif level == 3: 
        max_num = 500
        mode_name = "어려움"
    else: 
        max_num = 100
        mode_name = "보통"

    target_num = random.randint(1, max_num)
    attempts = 0 
    min_scope, max_scope = 1, max_num
    
    items = {"odd_even": False, "half": False}
    print(f" [{mode_name}] 모드 시작! 1 ~ {max_num} 사이의 숫자를 맞춰보세요.")
    print(" 힌트: 'hint' | 메인 메뉴: 'menu'")

    while True:
        user_input = get_clean_input(f"{attempts + 1}번째 시도")
        if user_input == "menu":
            print("게임을 중단하고 메인 메뉴로 돌아갑니다.")
            return 
        if user_input == "hint":
            use_hint(target_num, min_scope, max_scope, items)
            continue
        if not user_input.isdigit():
            print(" 숫자, 'hint', 또는 'menu'만 입력해주세요!")
            continue
        
        guess = int(user_input)
        attempts += 1 

        if guess < target_num:
            print(" UP!")
            if guess >= min_scope: min_scope = guess + 1
        elif guess > target_num:
            print(" DOWN!")
            if guess <= max_scope: max_scope = guess - 1
        else:
            print(f" 정답입니다! {attempts}번 만에 맞추셨네요.")
            
            name = get_clean_input("랭킹에 등록할 이름을 입력하세요", lower=False)
            
            ranking.append([attempts, name, mode_name])
            
            save_ranking() 
            print(" 랭킹이 저장되었습니다.")
            break
            
    retry = get_clean_input("한 판 더 하시겠습니까? (Y/N)")
    if retry in ["y", "yes"]: 
        play_game() 
    else:
        print("메인 메뉴로 돌아갑니다.")

def use_hint(target, min_s, max_s, items):
    print(" --- 아이템 가방 ---")
    print(f" 1. 홀수/짝수 확인 (사용가능: {not items['odd_even']})")
    print(f" 2. 범위 절반 줄이기 (사용가능: {not items['half']})")
    print(" 3. 취소")
    item = get_clean_input("아이템 선택")
    
    if item == "1":
        if items['odd_even']:
            print(" 이미 사용한 아이템입니다.")
        else:
            result = "짝수" if target % 2 == 0 else "홀수"
            print(f" 힌트: 정답은 [{result}]입니다.")
            items['odd_even'] = True 
    elif item == "2":
        if items['half']:
            print(" 이미 사용한 아이템입니다.")
        else:
            mid = (min_s + max_s) // 2
            print(f" 범위를 절반으로 줄입니다! (기존: {min_s}~{max_s})")
            if target <= mid:
                print(f" 정답은 {min_s} ~ {mid} 사이에 있습니다.")
            else:
                print(f" 정답은 {mid + 1} ~ {max_s} 사이에 있습니다.")
            items['half'] = True
    else:
        print("취소합니다.")

def show_ranking():
    print("[ 명예의 전당 TOP 5 ]")
    if not ranking:
        print("아직 등록된 랭킹이 없습니다.")
        return
    
    ranking.sort(key=lambda x: x[0])
    
    print("-" * 50)
    print(f"{'순위':<4} {'이름':^10} {'횟수':^8} {'난이도':^8}")
    print("-" * 50)
    
    for idx, data in enumerate(ranking[:5]):
        print(f"{idx + 1}위  {data[1]:^10} {data[0]:^8} {data[2]:^8}")
    print("-" * 50)
    input("엔터를 누르면 메뉴로 돌아갑니다...")

def admin_mode():
    global ranking
    print("[ 관리자 접근 모드 ]")
    pw = get_clean_input("관리자 비밀번호 입력 (취소: menu)")
    
    if pw == "menu": return
    if pw == "1234":
        print("--- 관리자 메뉴 ---")
        print(" 1. 랭킹 전체 초기화")
        print(" 2. 사용자 기록 삭제")
        
        choice = get_clean_input("작업 선택")
        if choice == "1":
            if get_clean_input("정말 초기화 하시겠습니까? (Y/N)") == "y":
                ranking = [] 
                save_ranking() 
                print(" 초기화 완료.")
        
        elif choice == "2":
            target_name = get_clean_input("삭제할 이름(정확히 입력)", lower=False)
            
            new_ranking = [r for r in ranking if r[1] != target_name]
            
            if len(new_ranking) < len(ranking):
                ranking = new_ranking
                save_ranking()
                print(f" '{target_name}' 님의 기록을 삭제했습니다.")
            else:
                print(f" '{target_name}' 님의 기록을 찾을 수 없습니다.")
    else:
        print(" 비밀번호 오류.")

def show_help():
    print("[ 도움말 ]")
    print(" - '1' 또는 'game' 입력: 게임 시작")
    print(" - 'menu' 입력: 언제든 메인 메뉴로 돌아가기")
    print(" - 'hint' 입력: 게임 도중 아이템 사용")
    input("엔터를 누르면 메뉴로 돌아갑니다...")

# ================= 메인 실행 코드 =================
while True: 
    menu = game_start()
    
    if menu == "1" or menu == "game":
        play_game()
    elif menu == "2" or menu == "ranking":
        show_ranking()
    elif menu == "3" or menu == "help":
        show_help()
    elif menu == "4" or menu == "admin":
        admin_mode()
    elif menu == "5" or menu == "exit":
        print("게임을 종료합니다.")
        break 
    else:
        print(" 잘못된 번호입니다.")