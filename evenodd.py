def EO( n):
    if (n ^ 1 == n + 1) :
        return True;
    else:
        return False;

number = int(input("Enter your number :"))

if EO(number):
    print(number," is even")

else:
    print(number,"is odd")    

