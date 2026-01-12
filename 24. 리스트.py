#자료구조 - 리스트/튜플/딕셔너리/셋
nums = [1, 2, 3] #리스트 : 순서가 있고, 값을 바꿀 수 있다.
num = (1, 2, 3) #튜플 : 순서가 있지만, 값을 바꿀 수는 없다.
person = {"name1": "송채연", "name2": "홍길동"} #딕셔너리 : 이름 : 값 (키:값)
u = {1, 2, 3} #셋 : 중복을 허용하지 않는 구조입니다.

#리스트
nums = [1, 2, 3]
print(nums[1]) #2
print(nums[2]) #3 인덱스 번호(첫번째는 0)

#값 변경
nums[2] = 25
print(nums)

#리스트 병합
nums2 = [34, 23, 78]
print(nums + nums2) 
print(nums*3)
print(type(nums))

#구조 변경 - 리스트 반복문
for n in nums2:
    print(n*3)
for n in range(len(nums2)):  #len() -> list안에 있는 값의 개수
    print(n*4)
    
#리스트 슬라이싱
nums = [10,20,30,40,50]
print(nums[1:4]) #range와 유사. 인덱스 1부터 시작 3에서 종료
print(nums[:4])
print(nums[2:])
print(nums[::2]) #2칸 건너서
print(nums[::-1]) #거꾸로 

scores = [70, 75, 65, 43, 24]
r_scores = scores[-3:]
print(r_scores) #최근 점수를 받겠다.


#리스트 메서드 - 도구, 방법
#리스트.메서드()
nums = []
#nums = 0 비어있음
nums.append(12) #12 추가
nums.append("송채연") #이름 추가
nums.append([10, 20]) 
print(nums)
#2차원 리스트 [12, '송채연', [10, 20]]
print(nums[2][1])  #선입선출
nums.insert(0, 20)
print(nums)
nums.extend([10,20])
print(nums)
nums.extend(["김병철"])
print(nums)

scores = [70, 75, 65, 43, 24]
for s in scores:
    if s >= 75:
        nums.append(s)
print(nums)

#삭제 - [20, 12, '송채연', [10, 20], 10, 20, '김병철', 75]
nums.remove(20) #지정 값 삭제(20이라는 숫자가 있으면 지우겠다..)
print(nums)
#삭제2 - pop() 인덱스로 삭제 및 반환
last = nums.pop(2) #[10,20] 저장 후 삭제
nums.pop(3) #저장하지 않고 삭제
print(last)
print(nums)
#삭제3
del nums[0] #값이 재사용 불가능한 형태로 삭제됨
print(nums)
#삭제4
""" nums.clear() #리스트 초기화
print(nums) """
#리스트 길이 확인 - len
print(len(nums)) #정수- range(len())
#개수(탐색) - count
print(nums.count(12))
#위치 찾기(탐색)- index
print(nums.index(75))

#순서 정렬 -  sort()
nums = [30,10,20]
#nums.sort(reverse=False) #False: 오름차순/True 내림차순
#뒤집기 - reverse()
nums.reverse() #뒤집기
print(nums)