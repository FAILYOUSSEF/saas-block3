for n in range(1, 4):
    print("round", n)
print("---------------------------------")
total = 0
for n in range(1, 4):
    total = total + n
    print("round", n, "total", total)
print("---------------------------------")
n= 1 
while n <= 3:
    n = n + 1
print("n at output:", n)
print("---------------------------------")
for n in range(1, 8):
    if n ==3:
        continue
    if n == 6:
        break
    print(n)
print("---------------------------------")
while True:
    n = int(input("what's n?"))
    if n > 0:
        break
for _ in range(n):
    print("meow")