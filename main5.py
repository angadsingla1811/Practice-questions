#Check if marks are between 50 and 90.
mark = int(input("Enter your marks:"))        
if(mark>50 and mark<90):
    print("You have good marks...")
else:
    print("Your marks are between 1 and 49 or 91-100")

#Method 2
mark2 = int(input("Enter your marks:"))  
if(mark2>50):
    if(mark2<90):
        print("You have to undergo training.")
    else:
       print("WELL DONE.... Excellent performance")
else:
    print("You are not eligible for training. NOT PROMOTED")