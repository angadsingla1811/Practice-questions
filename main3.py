#Take a word and count how many times the letter ‘a’ appears.
word = input("Enter a word:")
ctr = 0
for i in word:
    if i in 'a' or i in 'A':
        ctr = ctr+1
print("'A' comes", ctr, "number of times.")

#Method 2
ctr = 0
for i in word:
    if i == 'a' or i == 'A':
        ctr = ctr+1
print("'A' comes", ctr, "number of times.")