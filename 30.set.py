#set 
#생성/출력 (중복 제거 + 순서 없음)
s = {10,20,20,30}
#값 추가
s.add(40)
print(s)
#여러 값 추가
s.update([10,20,30,50])
print(s)
#값 삭제 remove()
#s.remove(99)
print(s)
#값 삭제 2 - discard 없으면 무시
s.discard(99)
#값 삭제 3 - pop()
x = s.pop()
print(x)
print(s)
#전체 삭제 - clear()
#s.clear()
print (20 in s)
names = ["민수","철수","민수","영희"]
uniqe = set(names)
print(uniqe)

#집합 연산
a = {1,2,3}
b = {3,4,5}
print(a|b) # 합집합 or
print(a&b) # 교집합 and
print(a-b) # 차집합 not
print(a^b) # 대칭차집합 xor
if a > 5 and b < 5:

print(""or"문자") # 앞이 비어 있으면 뒤를 선택
print("문"or"문자") # 앞이 있으면 앞을 선택
print("0" and "999") # 앞이 false면 앞을 변환
print("10" and "999") # 앞이 true면 뒤를 변환
#좌석 배치 변경 전/후
before={("A",1),("A",2),("B",1)}
after={("A",1),("B",1),("B",2)}
print("공통 좌석 :", before&after)
print("사라진 좌석 :", before-after)
print("추가된 좌석 :", after-before)
print("변경된 좌석 :", before^after)