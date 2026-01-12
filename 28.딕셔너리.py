# 리스트 1차원 2차원
# 딕셔너리
person = {"name1":"홍길동", "age":22, "s":[1,2,3]} # 이름: 값 키 : 값
print(person)
print(person["name1"])

student = {"name":"여동준", "age":"25", "grade":3}
print("이름:", student["name"])

person["name1"] = "YDJ"
person["age"] = 20
print(person)

for k in person: 
    print(k)    # key
    print(person[k])    # value

# 여러 학생 정보 관리
students = [
    {"name":"민수", "score":60},
    {"name":"성민", "score":80},
    {"name":"은혁", "score":70}
]

# [수정 1] for문 변수에는 값을 직접 넣는 게 아니라 변수명(s)만 써야 합니다.
for s in students: 
    print(s["name"], s["score"])

total = 0
for s in students: 
    total += s["score"]

# [수정 2] 학생 리스트의 길이(len)를 구해야 하므로 student가 아니라 students여야 합니다.
print("평균점수 :", total / len(students))

student = {"name":"여동준", "age":"25", "grade":3}
if student["grade"] >= 3:
    student["age"] = 21
else:
    student["result"] = "보통학생"

# keys / value / items 자주사용
# (여기서는 위에서 쓴 person을 그대로 사용했습니다)
print(person.keys())
print(person.values())
print(person.items())

# [수정 3] for문 문법에서 'in'이 빠졌습니다.
for k, v in person.items(): #('name1', '김병철')
    print(k, v)
    #딕셔너리 메서드
print(person.get("age"))
print(person.get("name1"))
#값 추가 / 갱신
print(person.update({"age":22,"city":"seoul"}))
print(person)

#값 삭제 1
a = person.pop("s")
print(a)
print(person)
#값 완전 삭제 2
del person("이름")
print(person)

#마지막 요소 삭제 - popitem()
k,v = person.popitem()
print(k,v)
print(person)

#전체 삭제 clear
person.clear()
print(person)
print(len(person)) #정수로 변환
#포함 여부 (키 기준) in
print("name1" in person)
print("age" in person)
