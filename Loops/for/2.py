'''
4 3 2 1
4 3 2
4 3
4

'''

for i in range(4, 0, -1):
    for j in range(4, 4-i, -1):
        print(j, end=" ")
    print()