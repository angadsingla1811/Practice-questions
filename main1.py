#Take 5 numbers from user and find the greatest using a for loop
greatest = 0
for i in range(5):
    num = int(input("Enter a number:"))
    if greatest<num:
        greatest = num
print("The greatest number is", greatest)