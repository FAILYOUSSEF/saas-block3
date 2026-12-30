n = 1
i=0
i = int(input("Your number:"))
while i != 37:
    if i > 37 :
        print("too big")
    elif i <37:
        print("too small")
    n+=1
    i = int(input("Your number:"))

print(f"well done, found it in {n} tries")
