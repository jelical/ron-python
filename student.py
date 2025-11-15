info = list(input("Hello please enter student full name and ID separated by space: ").split(" "))
while (info[2].isnumeric() != True):
    info = list(input("the data you gave us is wrong please enter full name and id separated by space: ").split(" "))

_id =info[2]
while ((len(_id) != 7) or (_id[0] != "0")):    
    info[2] = input("the data ou gave is wrong please enter a 7 digit number and first digit is 0: ")
    _id = info[2]
        
print (info[0], info[1], info[2])
     
