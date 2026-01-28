# Sheet 4 
# Write a Python program that print the letters of the “University” keyword except “v” letter.
word = "University"
for x in word :
    if x == "v" or x == "V" :
        continue 
    print (x)

# Write a Python program that print numbers from 0 to 5 several times, where you need to read the number of times from the user.
times = int(input ( "Enter how many times to loop : "))
for x in range (times) :
    print (x + 1 )
    for y in range (0,6) :
        print (y)


#  Write a Python program that print even numbers less than 20.
for x in range (0,20,2) :
    print (x)

