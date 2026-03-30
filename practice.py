print("WELCOME TO A BASIC CALCULATOR")
 
 try:
num1 = float(input("Enter the first number"))
num2 = float(input("Enter the second number"))

print("===MENU===")
print("1. operator, +")
print("2. operator, -")
print("3. operator, *")
print("4. Exit")

choice = int(input("Please enter your choice"))

if(choice == 1):
    print(num1+num2)

elif(choice == 2):
    print(num1-num2)

elif(choice == 3):
    print(num1*num2)

elif(choice == 4):
    print("Thank You For Using Our Calculator")
    else:
        print("INVALID CHOICE! PLEASE SELECT 1-4")
        except ValueError:
            print("Error: Please enter number only")