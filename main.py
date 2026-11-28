print("Half pyramid patterns of stars")
n=int(input("enter the numbers of rows you want:   "))
for i in range(n):
    for j in range(i+1):
        print("* ",end="")
    print()


