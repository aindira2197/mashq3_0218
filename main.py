# 1
n = int(input())
s = 0
for i in range(1, n + 1):
    if i % 5 == 0:
        s += i
print(s)

# 2
n = int(input())
count = 0
for i in range(1, n + 1):
    if i % 7 == 0:
        count += 1
print(count)

# 3
n = int(input())
for i in range(1, n + 1):
    print(i ** 4)

# 4
n = int(input())
s = 1
for i in range(1, n + 1):
    s *= (i + 1)
print(s)

# 5
n = int(input())
avg = 0
s = 0
for i in range(1, n + 1):
    s += i
avg = s / n if n != 0 else 0
print(avg)
