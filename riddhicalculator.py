print("simple calculator")
print("1. addition")
print("2. subraction")
print("3. multiplication")
print("4. division")
# Get the user's choice
choice= input (" enter your choice (1/2/3/4):")
# get the first number from the user
num1= float(input(" enter first number:"))
# get the second number from the user
num2= float(input(" enter second number:"))
# perform addition
if choice=="1":
    print(" result:", num1+num2)
# perform subtraction
elif choice=="2":
    print("result:", num1-num2)
# perform multipplication
elif choice =="3":
    print("result:", num1*num2)
#perform division
elif choice=="4":
       #check for division by zero
       if  num2 !=0:
        print (" result:", num1/ num2)
       else:
        print(" erroe: division by zero is not allowed.")
# handel invalid menu choice
else:
    print(" invalid chouice. please select 1,2,3,4.")
