import numpy as np

np.random.seed(42) #seed 값을 고정하는 함수 - 키

a = np.array([10, 20, 30])
print("a:", a)
print("a.shape:", a.shape) 

# arange / reshape 몇행 몇열
b = np.arange(1, 13).reshape(3, 4)
print("b:\n", b)

# 기본 통계
print("b.sum():", b.sum())
print("b.mean():", b.mean())
print("b.max():", b.max())
print("b.min():", b.min())

# 난수
r1 = np.random.rand(3)          # 0~1
r2 = np.random.randint(1, 11, size=5)  # 1~10
print("rand(3):", r1)
print("randint(1~10, 5개):", r2)

import numpy as np
a = np.array([10, 20, 30])
print(a.shape)   # (3,)

a = np.array([10, 20, 30])

a_1x3 = a.reshape(1, 3)
a_3x1 = a.reshape(3, 1)

print(a_1x3)
print(a_1x3.shape)

print(a_3x1)
print(a_3x1.shape)
