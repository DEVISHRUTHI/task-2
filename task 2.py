'''
Task 1 - swap
a = 10
b = 5
a = a^b
b = a^b
a = a^b

print("a=",a)
print("b=",b)

Task 2 - find the last 2 digits
num = int(input("Enter a num:"))
print(num%100)

Task 3 - Find the middle num
num = int(input("enter a num:"))
m = (num//100)%10
print(m)

Task 4 - find middle num and square it
num = int(input("enter a num:"))
m = (num//100)%10
s = m**2
print(s)

Task 5 - Find last digit
num = int(input("Enter a num:"))
print(num%10)

Task 6 - print the number and the sqaure

num = int(input("enter a num:"))
s = ((num//100)%10)**2
print (num)
print (s)

#If - else
#Task 1

num = float(input("Enter a number:"))
if num>0:
    print("Number is positive")
else:
    print("Number is negative")
    
Task 2
age = int(input("Enter age:"))
if age>=18:
    print("Eligible to Vote")
else:
    print("Not Eligible to Vote")
    
Task 3
num = float(input("Enter a num:"))
if num%2==0:
    print("Even number")
else:
    print("Odd number")

Task 4
num = int(input("Enter a num:"))
if num%5==0:
    print("Num is divisible by 5")
else:
    print("Num is not divisible by 5")

Task 5

a = int(input("Enter a :"))
b = int(input("Enter b :"))
if a>b:
    print("a is the greatest number")

else:
    print("b is the greatest number")

Task 6
a = int(input("Enter a :"))
b = int(input("Enter b :"))
c = int(input("Enter c :"))
if a>b and a>c:
    print("a is greater")
elif b>a and b>c:
    print ("b is greater")
else:
    print("c is greater")
    
Task 7
m = int(input("Enter mark:"))
if m>=90:
    print("O grade")
elif m>=76 and m<=85:
    print("A grade")
elif m>=51 and m<=75:
    print("B grade")
elif m>=35 and m<=50:
    print ("C grade")
else:
    print("FAIL")
    
Task 8-simple calc

a= int(input("Enter a:"))
b= int(input("Enter b:"))
op = input("Enter a operator:")
if op =="+":
    print("Ans =",a+b)
elif op == "-":
    print("Ans =",a-b)
elif op == "*":
    print("Ans =",a*b)
elif op == "/":
    print ("Ans =",a/b)
else:
    print("Enter a valid operator!!")
    
Task 9
m1 = int(input("Enter m1:"))
m2 = int(input("Enter m2:"))
m3 = int(input("Enter m3:"))

sum =(m1+m2+m3)
if(sum>= 275):
    print("Distinction")
elif sum>=200 and sum<=274:
    print("A grade")
elif sum>=100 and sum<=199:
    print("B grade")
else:
    print("Attempt")
    
Task 10
num = int(input("Enter a num:"))
if num%3==0 and num%7==0:
    print("Number is divisible by 3 and 7")
else:
    print("Number is not divisible by 3 and 7")
    
Task 11
ch = input("Enter a letter:")
if ch == "a" "e" "i" "o" "u":
    print ( ch," is a vowel")
else:
    print (ch," is a consonant")
    
Task 12
x =input("Enter a value:")
if x>="A" and x<="Z" or x>="a" and x<="z":
    print( "It is a alphabet ")
elif x>="0" and x<="9":
    print(" It is a number")
else:
    print("special character")

Task13
y = int(input("Ent year:"))
if (y %4==0 and y%100!=0) or (y%400==0):
    print("Leap year")
else:
    print("Not an leap year")
'''


