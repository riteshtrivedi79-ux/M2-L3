a=(input("enter your number - "))
number1= int(a[0])**3
number2= int(a[1])**3
number3= int(a[2])**3
while (number1+number2)+number3 ==int(a) :
    print("this is an armstrong number")
    break
else :
    print("this is not an armstrong number")
