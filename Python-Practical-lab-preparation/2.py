'''Write a program that counts the number of digits in a positive integer without
converting it into a string. For example, input 58321 should produce 5.'''

num=int(input("Enter the number:"))
count=0
while num>0:
        num=num//10
        count+=1
print(f'number of count: {count}')