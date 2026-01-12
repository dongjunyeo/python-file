def factorial(n):
    # n이 1 이하(1, 0, 음수 등)일 때 재귀를 멈추도록 수정
    if n <= 1:
        return 1
    
    return n * factorial(n - 1)

print(factorial(5))