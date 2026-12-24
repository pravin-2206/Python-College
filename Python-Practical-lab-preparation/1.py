'''Write a program that searches a number in a list and terminates the loop using break
once the number is found.
'''
       
lists = [1, 5, 6, 8, 7, 22]

n = int(input("Enter number to search: "))

for i in lists:
    if n == i:
        print("Number found:", i)
        break
else:
    print("Number not found")
