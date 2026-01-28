# Sheet 3
# Write a program that checks if a number is positive, negative, or zero.
num = float ( input (" Enter number : "))
if num > 0 :
    print ("number is positive ")
elif num < 0 :
    print (" number is negetive ")
else :
    print (" number == 0")

#Write a program that checks if a number is even or odd using an if-else statement. 
num = float ( input (" Enter number : "))
if num % 2 == 0 :
    print (" number is even ")
else : 
    print (" number is odd")

#Write a program that prints "Eligible" if a person’s age is 18 or above, otherwise prints "Not eligible". 
age = float ( input (" Enter your age : "))
if age >= 18 :
    print ("Eligible")
else :
    print("Not eligible")

# Write a program using nested if statements to check if a number is positive and also greater than 100.
num = float ( input (" Enter number : "))
if num > 0 :
    if num > 100 :
        print ("numer is positive and greater than 100")
    else :
        print ("numer is positive and not greater than 100")

# Write a program that reads a grade (A, B, C, D, F) and prints a message based on it using if-elif-else. 
grade = int ( input (" enter score : "))
if grade > 90 :
    print ("A")
elif grade > 80 :
    print ("B")
elif grade > 65 :
    print ("C")
elif grade > 50 :
    print ("D")
else :
    print ("F")

