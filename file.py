with open ("Codingal.txt","w") as file:
    file.write("Whatsup im bunny iam 1")
file.close()
with open("Codingal.txt","r") as file:
    data = file.readlines()
    print("Words in this file....") 
    for line in data:
        word = line.split()
    print("Word")
file.close()
