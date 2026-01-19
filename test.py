def add(a,b):
    return a + b
def multiply(a,b):
    return a * b
def fib(n):
    if n==0 or n==1:
        return n
    else:
        return fib(n-1) + fib(n-2)
def test_23(name):
    print(f "good morning{name}")
    