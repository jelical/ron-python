import math
    
shape = str(input("Enter c for circule calculetion or r for racktangle "))

while shape not in ["c", "C", "r", "R"]:
    shape = input("you entered the wrong data please enter c or r ")

if shape in ["r", "R"]:
    w, h = input("Please enter width and height of the rectangle separated by comma: ").split(",")
    area = int(w.strip()) * int(h.strip())

elif shape in ["c", "C"]:
    rad = input("please enter radius of circule ")
    area = math.pi * (int(rad) ** 2)

print (area)
print ("Thank you goodbye! ")
