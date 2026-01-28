# Sheet 5 
# Section 1: Lists:
# Create a list named numbers containing the values: 1, 3, 5, 7, 9. 
numbers = [ 1,3,5,7,9]
# Add the number 11 to the end of the list.
numbers.append(11)
#Remove the number 3
numbers.remove(3)
#  Print the length of the list 
print(len(numbers))
# Count how many odd numbers it 
count = 0
for x in numbers :
    if x % 2 != 0 :
        count += 1
print (x)

#What is the output of the following code? 
# fruits = ["apple", "banana", "cherry"] 
# fruits[1] = "orange" -> ["apple","orange","cherry"]
# fruits.append("mango") -> ["apple","orange","cherry","mango"]
# print(fruits) -> ["apple","orange","cherry","mango"]

# Write a program that creates a list of 5 student names. 
names = ["ahmed","moataz","mohamed","ziad","faroaq"]
# Print the first and last names. 
print(names[0])
print (names[-1])
# Print the names in reverse order.
names.reverse()

# Fix the errors in the following code:
colors = ["red", "green", "blue"]
# colors.add("yellow") -> Error  # (add) use to sets 
colors.append ("yellow") # ["red", "green", "blue" , "yellow"]
# print(colors[3]) -> Error
print(colors[3]) # yellow

#Section 2: Tuples: 
#Create a tuple named days that contains the days of the week.
days = ("Saturday","Sunday","Monday","Tuesday","Wednesday","Thursday","Friday")
#days = ["Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
#Print the third day
print (days[2])
#Try to change the first day. What happens? -> Error
# What is the output of the following code? 
data = (10, 20, 30) 
x, y, z = data # -> x=10 , y= 20 , z= 30
print(y + z) # -> 50

#Create a tuple named info that stores your name, age, and city.
info = ("name " , "age" ,"city=")
#Use indexing to print your age only.
print (info[1])

# Convert the following tuple into a list: (Use the built-in function list[ ]) t = (4, 5, 6)
t = (4, 5, 6)
x_list = list (t)

#Section 3: Sets 
#Create a set A = {1, 2, 3, 4} and another set B = {3, 4, 5, 6}. 
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}
#Print the union, intersection, and difference of the two sets.
print ( A | B ) # {1,2,3,4,5,6}
print ( A & B ) # {3,4}
print ( A - B ) # {1,2}

# What is the output of the following code? 
s = {2, 4, 6} 
s.add(8)  # { 2,3,6,8}
s.remove( 4) # { 2,6,8}
s.add(2) # { 2,6,8}
print(s) # { 2,6,8}

# Write code that removes duplicates from the following list by converting it into a set:
names = ["Ali", "Omar", "Ali", "Hoda", "Omar"]
nemes_set = set(names)


