import random
def dice(x):
    a = int(random.random() * x + 1)
    if a == x + 1:
        a = x;
    print (a)

    
for i in range(6):
    dice(6)


    
