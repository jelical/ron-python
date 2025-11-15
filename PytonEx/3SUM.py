num = int(input("please enter 3 diget number: "))
x = num % 10
y = (num // 10) % 10
z = (num // 100) % 10
ans = z + y + x
print (" the answer is: ",ans)
