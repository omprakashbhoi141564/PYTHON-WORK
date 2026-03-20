def fibonacci(n):
    if n <= 1:
        return n
    else:
        return fibonacci(n-1)+fibonacci(n-2)
print(fibonacci(6))

def fib(n):
    if n<=1:
        return n
    else:
        return fib(n-1)+fib(n-2)
n=6