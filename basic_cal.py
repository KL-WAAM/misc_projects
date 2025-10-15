#basic calculator
a = int(input("enter a value ="))
b = int(input("enter b value ="))
def add(a,b):
    return(a+b)
def sub():
    x=a-b
    print(x)
    return
def mul():
    x=a*b
    print(x)
    return
def div(a,b):
    print(a-b)
    return
print("select")
print("1.add 2.sub 3.mul 4.div")
o = int(input("your choice ="))
print(o)
if (o==1):
    print(a+b)
elif (o==2):
    sub()   
elif (o==3):
    mul()
else:
    div(a,b)
