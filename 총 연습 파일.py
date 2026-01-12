import random
import time
import sys

# [유틸리티] 텍스트 천천히 출력하는 효과
def type_print(text, delay=0.03):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

# [유틸리티] 안전한 입력 받기
def get_choice(prompt, options):
    while True:
        user_input = input(f"{prompt} {options} >> ").strip().lower()
        if user_input in options:
            return user_input
        print(" 잘못된 입력입니다. 다시 입력해주세요.")

# ==========================================
# [클래스 설계] 생명체(Entity) -> 플레이어 / 몬스터
# ==========================================
class Entity:
    def __init__(self, name, hp, power):
        self.name = name
        self.max_hp = hp
        self.hp = hp
        self.power = power

    @property
    def is_alive(self):
        return self.hp > 0

    def take_damage(self, amount):
        self.hp = max(0, self.hp - amount)
        print(f" ⚔️ {self.name}이(가) {amount}의 피해를 입었습니다! (남은 HP: {self.hp}/{self.max_hp})")

class Player(Entity):
    def __init__(self, name, job):
        if job == "1": # 전사
            super().__init__(name, hp=100, power=15)
            self.job_name = "전사"
            self.mp = 30
        else: # 마법사
            super().__init__(name, hp=70, power=25)
            self.job_name = "마법사"
            self.mp = 100
        
        self.max_mp = self.mp
        self.potions = 3

    def show_status(self):
        print(f"\n [ {self.name} ({self.job_name}) 상태 ]")
        print(f" HP: {self.hp}/{self.max_hp} | MP: {self.mp}/{self.max_mp}")
        print(f" 물약: {self.potions}개 남음")
        print("-" * 40)

    def attack(self, target):
        dmg = random.randint(self.power - 3, self.power + 3)
        print(f"\n 🗡️ {self.name}의 일반 공격!")
        target.take_damage(dmg)

    def skill(self, target):
        cost = 15
        if self.mp < cost:
            print(" 💦 마나가 부족하여 스킬을 쓸 수 없습니다! (일반 공격으로 전환)")
            self.attack(target)
            return

        self.mp -= cost
        if self.job_name == "전사":
            dmg = int(self.power * 2.5) # 전사는 한방 딜
            skill_name = "필살 베기"
        else:
            dmg = int(self.power * 1.8) # 마법사는 덜 아프지만 마나가 많음
            skill_name = "파이어볼"
        
        print(f"\n 🔥 {self.name}의 스킬 발동! [{skill_name}]")
        target.take_damage(dmg)

    def use_potion(self):
        if self.potions > 0:
            heal = 40
            self.hp = min(self.max_hp, self.hp + heal)
            self.potions -= 1
            print(f"\n 🧪 포션을 마셨습니다. 체력이 회복됩니다. (HP: {self.hp})")
        else:
            print("\n ❌ 포션이 다 떨어졌습니다!")

class Monster(Entity):
    def __init__(self, level):
        names = ["슬라임", "고블린", "오크", "늑대인간", "드래곤"]
        # 레벨에 따라 몬스터 강해짐
        name = names[min(level, len(names)-1)]
        hp = level * 30 + random.randint(0, 20)
        power = level * 5 + random.randint(2, 5)
        super().__init__(name, hp, power)
        self.level = level

    def attack_player(self, target):
        dmg = random.randint(self.power - 2, self.power + 5)
        print(f" 👾 {self.name}의 공격!")
        target.take_damage(dmg)

# ==========================================
# [게임 시스템] 메인 로직
# ==========================================
def game_main():
    print("\n" + "="*40)
    print(f"{'⚔️ TEXT RPG : DUNGEON SLAYER ⚔️':^40}")
    print("="*40)
    
    name = input(" 모험가의 이름을 입력하세요 >> ").strip()
    if not name: name = "용사"

    print("\n 직업을 선택하세요:")
    print(" 1. 전사 (높은 체력, 강력한 한방)")
    print(" 2. 마법사 (높은 공격력, 다양한 스킬 활용)")
    job = get_choice("선택", ["1", "2"])

    player = Player(name, job)
    type_print(f"\n [시스템] {player.job_name} '{player.name}'님이 던전에 입장했습니다...")
    
    dungeon_level = 1

    while True:
        # 1. 몬스터 출현
        monster = Monster(dungeon_level)
        print("\n" + "#"*40)
        type_print(f" ⚠️  야생의 [Lv.{dungeon_level} {monster.name}]이(가) 나타났습니다!")
        print("#"*40)

        # 2. 전투 루프
        turn = 0
        while player.is_alive and monster.is_alive:
            turn += 1
            print(f"\n --- [Turn {turn}] ---")
            player.show_status()
            
            # 플레이어 행동 선택
            print(" 1.공격  2.스킬(MP 15)  3.포션  4.도망")
            action = get_choice("행동", ["1", "2", "3", "4"])

            if action == "1":
                player.attack(monster)
            elif action == "2":
                player.skill(monster)
            elif action == "3":
                player.use_potion()
                # 포션은 턴을 소모하지 않음 (보너스)
                continue 
            elif action == "4":
                if random.random() > 0.5:
                    print(" 🏃‍♂️ 성공적으로 도망쳤습니다!")
                    break # 전투 종료 (다음 층으로)
                else:
                    print(" 🔒 도망에 실패했습니다! 몬스터에게 잡혔습니다.")

            # 몬스터 반격 (몬스터가 살아있고, 플레이어가 도망가지 않았을 때)
            if monster.is_alive and action != "4":
                time.sleep(0.5)
                monster.attack_player(player)

            # 사망 체크
            if not player.is_alive:
                print("\n 💀 눈앞이 깜깜해집니다... 당신은 사망했습니다.")
                print(f" 최종 기록: 지하 {dungeon_level}층")
                return # 게임 종료

        # 3. 전투 종료 처리
        if not monster.is_alive:
            print(f"\n 🎉 {monster.name}을(를) 처치했습니다!")
            reward_potion = random.choice([True, False])
            if reward_potion:
                player.potions += 1
                print(" 🎁 전리품으로 [포션]을 획득했습니다!")
            
            # 레벨업 효과 (마나 회복)
            player.mp = min(player.max_mp, player.mp + 20)
            print(" (전투 승리 보상: MP 20 회복)")

            # 다음 층 이동
            input("\n [엔터]를 누르면 다음 층으로 내려갑니다...")
            dungeon_level += 1
        
        elif action == "4":
            # 도망쳤을 경우 같은 층 다시 진행할지, 내려갈지 등 로직
            # 여기서는 그냥 다음 층으로 이동 처리
            input("\n [엔터]를 누르면 다음 지역으로 이동합니다...")
            dungeon_level += 1

if __name__ == "__main__":
    game_main()