def Fibonacci_Loop(number):
    old = 1
    new = 1
    for itr in range(number-1):
        tmpValue = new
        new = old
        old = old + tmpValue
    return new

def Fibonacci_Loop_Pythonic(number):
    old, new = 1, 1
    for itr in range(number-1):
        tmpValue = new
        new, old = old, old + tmpValue
    return new

print(Fibonacci_Loop(10))
print(Fibonacci_Loop_Pythonic(10))

def rabbitz(n, k):
    gen = 1
    child = 1
    new_adult = 0
    old_adult = 0
    while gen < n:
        new_adult = child
        child = old_adult*k
        old_adult = new_adult + old_adult
        gen += 1
        
    total = old_adult + child
    return total

print(rabbitz(28,3))