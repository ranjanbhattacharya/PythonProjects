x=int(input("Enter value for X:"))
y=int(input("Enter Value for Y:"))

for i in range(0,y):
    for j in range(1,x+1):
        print(x*i+j,end="\t")
    print("")
