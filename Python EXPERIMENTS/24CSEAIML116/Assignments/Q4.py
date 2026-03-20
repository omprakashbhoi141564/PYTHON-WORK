#4. WAP to check whather the string is summetrical or palindrome.
x = input("Enter a string:")
z =(str(str(x[::-1]))) 
if x==z:
    print("it is a palindrome.")
else:
    print("It is not a palinfrome")
    