print("Enter marks obtained in 5 subjects")
m1=int(input("enter any number"))
m2=int(input("enter any number"))
m3=int(input("enter any number"))
m4=int(input("enter any number"))
m5=int(input("enter any number"))
avg=(m1+m2+m3+m4+m5)/5
print(avg)
avg=int(avg)
validrange=range(0,101)
if avg not in validrange:
    print("invalid input")
elif  avg in range(91,101):
    print("ur grade is a1")
elif  avg in range(81,91):
    print("ur grade is a2")
elif  avg in range(71,81):
    print("ur grade is b1")
elif  avg in range(61,71):
    print("ur grade is b2")
elif  avg in range(51,61):
    print("ur grade is c1")
elif  avg in range(41,51):
    print("ur grade is c2")
elif  avg in range(33,41):
    print("ur grade is d1")
elif  avg in range(21,33):
    print("ur grade is e1")
elif  avg in range(0,21):
    print("ur grade is e2")



