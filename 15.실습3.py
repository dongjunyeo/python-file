#조건문


#다중, 중첩 조건문
#로그인을 하고, 
# 사용한 금액이 어느정도인가요? input
#1천만원 5천만원, 1억  -> 등급 어떤 등급이고, 혜택은 어떤게 있다.
id = "송채연"
passward  = "1234"
id_input = input('아이디를 입력하세요 : ')
passward_input = input('비밀번호를 입력하세요 : ')
if id_input == id and passward_input == passward:
    print('로그인 완료되었습니다.')
    money = int(input('사용한 금액이 어느정도인가요? '))
    if money >= 1000000000 :
        print('VIP 등급입니다. 500만원의 상품권을 드립니다.')
    elif money >= 50000000:
        print('GOLD 등급입니다. 100만원의 상품권을 드립니다.')
    elif money >= 10000000:
        print('SILVER 등급입니다. 50만원의 상품권을 드립니다.')
    else:
        print('START 등급입니다. 혜택은 없습니다.')
else:
    print('아이디나 비밀번호가 틀렸습니다.')


#여러분의 지갑에 얼마 있나요? 카드에...
t = "오늘 점심은..."
money_card = int(input('여러분의 카드에 얼마 있나요? : '))
if money_card >= 20000:
    print(f'{t} 치킨이다!')
elif money_card >= 10000:
    print(f'{t} 떡볶이다!')
elif money_card >= 1000:
    print(f'{t} 컵라면이다!')
else:
    print(f'{t} 굶는다!')