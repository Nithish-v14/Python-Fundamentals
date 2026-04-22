def sum_n(n):
    if n == 1:          # Base condition
        return 1
    else:
        return n + sum_n(n - 1)   # Recursive call

num = 5
print("Sum is:", sum_n(num))