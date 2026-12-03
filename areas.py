def f(t, a, b=0):
    if t == 1:
        return 3.14159 * a * a
    elif t == 2:
        return a * b
    elif t == 3:
        return 0.5 * a * b
    else:
        return 0

r1 = f(1, 5)
print("area", r1)
r2 = f(2, 4, 6)
print("area", r2)
r3 = f(3, 3, 8)
print("area", r3)
