def myFunction (a, b):
    return a + b;
x = myFunction(5,5)
print(x)

def num (a):
    if a%2 == 0:
        print("Even Number");
    else:
        print("Odd Number");
num(4)

#Recursion in Function...
def show(x):
    if x == 0:
        return
    print(x)
    show(x-1)
show(5)

def fact (f):
    if (f == 1 or f == 0):
        return 1
    return fact(f-1) * f
print(fact(5))