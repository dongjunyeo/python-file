import random
import os

# ====================================================
# [전역 상수]
# ====================================================
HANGMAN_PICS = [
    """
      +---+
      |   |
          |
          |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
          |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
      |   |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|   |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|\  |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|\  |
     /    |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|\  |
     / \  |
          |
    =========
    """
]

WORD_DATA = {
    "1": ["apple", "banana", "grape", "orange", "lemon", "melon", "cherry"],
    "2": ["tiger", "lion", "cat", "dog", "bear", "rabbit", "monkey"],
    "3": ["python", "java", "coding", "server", "network", "algorithm", "linux"]
}
CATEGORY_NAMES = {"1": "과일", "2": "동물", "3": "IT용어"}

DIFFICULTY_SETTINGS = {
    "1": {"lives": 10, "multiplier": 1.0, "name": "쉬움"},
    "2": {"lives": 6, "multiplier": 1.2, "name": "보통"},
    "3": {"lives": 4, "multiplier": 1.5, "name": "어려움"}
}

FILENAME = "ranking_hangman.txt"

# ====================================================
# [파일 입출력 함수]
# ====================================================
def load_ranking():
    ranking_list = []
    try:
        if not os.path.exists(FILENAME):
            f = open(FILENAME, "w", encoding="utf-8")
            f.close()
            return ranking_list 

        f = open(FILENAME, "r", encoding="utf-8")
        lines = f.readlines()
        f.close()

        i = 0
        while i < len(lines):
            line = lines[i].strip()
            if line != "":
                parts = line.split(",")
                if len(parts) >= 4:
                    try:
                        score = float(parts[0])
                        name = parts[1]
                        diff = parts[2]
                        cate = parts[3]
                        ranking_list.append([score, name, diff, cate])
                    except ValueError:
                        pass 
            i += 1

    except Exception:
        print("파일을 불러오는 중 오류가 발생했습니다.")
    
    return ranking_list

def save_ranking(ranking_list):
    try:
        f = open(FILENAME, "w", encoding="utf-8")
        i = 0
        while i < len(ranking_list):
            data = ranking_list[i]
            # data = [점수, 이름, 난이도, 카테고리]
            f.write(str(data[0]) + "," + data[1] + "," + data[2] + "," + data[3] + "\n")
            i += 1
        f.close()
    except Exception:
        print("저장 중 오류가 발생했습니다.")

# ====================================================
# [기능 함수]
# ====================================================

def get_valid_input(prompt):
    s = input(prompt + " : ").strip()
    return s

def calculate_score(lives, word_len, wrong_count, multiplier):
    base_score = (lives * 10) + (word_len * 5)
    penalty = (wrong_count * 3)
    final_score = (base_score - penalty) * multiplier
    return round(final_score, 1)

def display_status(current_word_state, lives, tried_letters, wrong_count):
    print("\n" + "="*40)
    
    pic_index = wrong_count
    if pic_index >= len(HANGMAN_PICS):
        pic_index = len(HANGMAN_PICS) - 1
    print(HANGMAN_PICS[pic_index])
    
    word_display = ""
    i = 0
    while i < len(current_word_state):
        word_display = word_display + current_word_state[i] + " "
        i += 1
    print(" [단어] " + word_display)
    print(" [남은 목숨] " + str(lives) + "회")
    
    tried_display = ""
    i = 0
    while i < len(tried_letters):
        tried_display = tried_display + tried_letters[i] + ", "
        i += 1
    print(" [시도한 글자] " + tried_display)
    print("="*40)

def play_game(ranking_list):
    print("\n[ 게임 설정 ]")
    print(" 1. 과일  2. 동물  3. IT용어")
    cat_choice = get_valid_input("카테고리를 선택하세요(1~3)")
    
    if cat_choice not in WORD_DATA:
        print(" 잘못된 선택입니다. 랜덤으로 'IT용어'가 선택됩니다.")
        cat_choice = "3"
    
    print(" 1. 쉬움(목숨 10개)  2. 보통(목숨 6개)  3. 어려움(목숨 4개)")
    diff_choice = get_valid_input("난이도를 선택하세요(1~3)")
    
    if diff_choice not in DIFFICULTY_SETTINGS:
        print(" 잘못된 선택입니다. 기본값 '보통'으로 시작합니다.")
        diff_choice = "2"
    
    selected_words = WORD_DATA[cat_choice]
    secret_word = random.choice(selected_words)
    
    setting = DIFFICULTY_SETTINGS[diff_choice]
    lives = setting["lives"]
    multiplier = setting["multiplier"]
    difficulty_name = setting["name"]
    category_name = CATEGORY_NAMES[cat_choice]
    
    current_word_state = []
    i = 0
    while i < len(secret_word):
        current_word_state.append("_")
        i += 1

    tried_letters = []
    wrong_count = 0  
    
    print("\n >> [" + category_name + "] / [" + difficulty_name + "] 모드로 시작합니다!")
    
    running = True
    while running:
        display_status(current_word_state, lives, tried_letters, wrong_count)
        
        user_input = input(" 글자 입력(1개) : ").strip()
        
        if user_input == "":
            print(" [!] 내용을 입력해주세요.")
            continue 
        
        if len(user_input) > 1:
            print(" [!] 한 글자만 입력해주세요.")
            continue
            
        if user_input.isalpha() == False: 
            print(" [!] 영문 알파벳만 입력 가능합니다.")
            continue
        
        guess = user_input.lower()
        if guess in tried_letters:
            print(" [!] 이미 시도한 글자입니다.")
            continue
        
        tried_letters.append(guess)
        
        if guess in secret_word:
            print(" >> 정답! 글자가 있습니다.")
            i = 0
            while i < len(secret_word):
                if secret_word[i] == guess:
                    current_word_state[i] = guess
                i += 1
        else:
            print(" >> 땡! 글자가 없습니다.")
            lives = lives - 1
            wrong_count = wrong_count + 1
            
        if "_" not in current_word_state:
            print("\n " + "*"*30)
            print(" 축하합니다! 정답은 [" + secret_word + "] 입니다.")
            print(" " + "*"*30)
            
            score = calculate_score(lives, len(secret_word), wrong_count, multiplier)
            print(" [점수 계산] 최종 점수: " + str(score) + "점")
            
            name = get_valid_input(" 랭킹에 등록할 닉네임을 입력하세요")
            
            ranking_list.append([score, name, difficulty_name, category_name])
            save_ranking(ranking_list)
            print(" 랭킹이 저장되었습니다.")
            running = False 
            
        if lives <= 0:
            display_status(current_word_state, lives, tried_letters, len(HANGMAN_PICS)-1)
            print("\n [Game Over] 목숨이 다했습니다.")
            print(" 정답은 [" + secret_word + "] 였습니다.")
            running = False 

def show_rank(ranking_list):
    print("\n [ 명예의 전당 (Top 5) ]")
    
    if len(ranking_list) == 0:
        print(" 아직 등록된 기록이 없습니다.")
        return 

    ranking_list.sort(key=lambda x: x[0], reverse=True)
    
    print("-" * 60)
    print(" 순위   이름      점수     난이도    카테고리")
    print("-" * 60)
    
    i = 0
    rank = 1
    while i < len(ranking_list) and i < 5:
        data = ranking_list[i]
        print(" " + str(rank) + "위   " + data[1] + "\t" + str(data[0]) + "\t " + data[2] + "\t  " + data[3])
        i += 1
        rank += 1
        
    print("-" * 60)
    input(" 메뉴로 돌아가려면 엔터를 누르세요...")

def admin_mode(ranking_list):
    print("\n [ 관리자 모드 ]")
    pw = get_valid_input(" 관리자 비밀번호 입력 (취소: menu)")
    
    if pw == "menu":
        return
    
    if pw == "1234":
        print(" 1. 랭킹 전체 초기화")
        print(" 2. 특정 이름 삭제") # [메뉴 추가]
        
        choice = get_valid_input("작업 선택")
        
        if choice == "1":
            check = get_valid_input(" 정말 초기화 하시겠습니까? (y/n)")
            if check.lower() == 'y':
                ranking_list.clear() 
                save_ranking(ranking_list) 
                print(" 랭킹이 초기화되었습니다.")
                
        # [삭제 기능 구현]
        elif choice == "2":
            target_name = get_valid_input(" 삭제할 이름을 입력하세요")
            
            new_list = []      # 삭제되지 않은 데이터를 담을 임시 리스트
            deleted_count = 0  # 삭제된 개수 세기
            
            # while 문으로 순회하며 이름 확인
            i = 0
            while i < len(ranking_list):
                # ranking_list[i] -> [점수, 이름, 난이도, 카테고리]
                # 이름은 1번 인덱스
                if ranking_list[i][1] != target_name:
                    new_list.append(ranking_list[i]) # 이름이 다르면 유지
                else:
                    deleted_count += 1               # 이름이 같으면 삭제(추가 안함)
                i += 1
            
            if deleted_count > 0:
                # 원본 리스트 비우고 다시 채우기 (전역 리스트 업데이트 효과)
                ranking_list.clear()
                
                j = 0
                while j < len(new_list):
                    ranking_list.append(new_list[j])
                    j += 1
                
                # 파일에도 저장
                save_ranking(ranking_list)
                print(" '" + target_name + "' 님의 기록 " + str(deleted_count) + "개를 삭제했습니다.")
            else:
                print(" 해당 이름의 기록을 찾을 수 없습니다.")
        else:
            print(" 잘못된 번호입니다.")

    else:
        print(" 비밀번호가 틀렸습니다.")

# ====================================================
# [메인 실행부]
# ====================================================
def main():
    ranking_list = load_ranking()
    
    running = True
    while running:
        print("\n" + "="*30)
        print("      HANGMAN GAME      ")
        print("="*30)
        print(" 1. 게임 시작")
        print(" 2. 랭킹 보기")
        print(" 3. 관리자 모드")
        print(" 4. 종료")
        print("-" * 30)
        
        menu = input("메뉴 선택 : ").strip()
        
        if menu == "1":
            play_game(ranking_list) 
        elif menu == "2":
            show_rank(ranking_list) 
        elif menu == "3":
            admin_mode(ranking_list) 
        elif menu == "4":
            print(" 게임을 종료합니다.")
            running = False
        else:
            print(" 올바른 번호를 입력해주세요.")

main()