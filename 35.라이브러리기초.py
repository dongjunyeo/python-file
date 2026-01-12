import math
#수학 내장 / 내부 라이브러리

print("pi =", math.pi)
print("sqrt(25) =", math.sqrt(25))
print("pow(2, 10) =", math.pow(2, 10))
print("ceil(3.14) =", math.ceil(3.14)) #값올림
print("floor(3.99) =", math.floor(3.99)) #값내림

#pi = 3.141592653589793
#sqrt(25) = 5.0
#pow(2, 10) = 1024.0
#ceil(3.14) = 4
#floor(3.99) = 3

import random

random.seed(42)

nums = [1, 2, 3, 4, 5]
print("원본:", nums)

# 1) random(): 0.0 ~ 1.0
print("random() =", random.random())

# 2) randint(a, b): a ~ b (양끝 포함)
print("randint(1, 10) =", random.randint(1, 10))

# 3) randrange(start, stop, step): stop 미포함
print("randrange(0, 10, 2) =", random.randrange(0, 10, 2))

# 4) choice(리스트): 하나 뽑기
print("choice(nums) =", random.choice(nums))

# 5) choices(리스트, k=N): 복원추출(중복 가능)
print("choices(nums, k=3) =", random.choices(nums, k=3))

# 6) sample(리스트, k=N): 비복원추출(중복 불가)
print("sample(nums, k=3) =", random.sample(nums, k=3))

# 7) shuffle(리스트): 원본 자체를 섞음(리턴값 None)
random.shuffle(nums)
print("shuffle 후:", nums)

import os

print("현재 작업 폴더:", os.getcwd())

files = os.listdir()
print("현재 폴더 파일/폴더 개수:", len(files))
print("앞 10개:", files[:10])

# 폴더 존재 확인
print("students.csv 존재?", os.path.exists("students.csv"))

import os

print("현재 작업 폴더:", os.getcwd())

files = os.listdir()
print("현재 폴더 파일/폴더 개수:", len(files))
print("앞 10개:", files[:10])

# 폴더 존재 확인
print("students.csv 존재?", os.path.exists("students.csv"))


import os

path = os.path.join("demo_os", "hello.txt")

# 파일 쓰기(없으면 자동 생성)
with open(path, "w", encoding="utf-8") as f:
    f.write("Hello!\n")
    f.write("파일이 생성되었습니다.\n")

print("파일 생성:", os.path.abspath(path))

# 파일 읽기
with open(path, "r", encoding="utf-8") as f:
    print("---- 파일 내용 ----")
    print(f.read())