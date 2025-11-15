num = int(input("please enter 3 diget number: "))
x = num % 10
y = (num // 10) % 10
z = (num // 100) % 10
ans = z + y + x
if x == 6:
    print("we found 6!")
print (" the answer is: ",ans)
