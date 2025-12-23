#Take 5 numbers and count how many are even & odd.
e_ctr = 0
o_ctr = 0
for i in range(5):
    num = int(input("Enter a number:"))
    if (num%2 == 0):
        e_ctr = e_ctr+1
    else:
        o_ctr = o_ctr+1
print("There were", e_ctr, "even numbers and", o_ctr,"odd numbers.")    