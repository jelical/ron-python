while True:
    a = input("Enter your name ")
    if a.isdigit():
        print("name can not be numeric")
        continue
    print(f"Thank you, {a}. Bye")
    break
