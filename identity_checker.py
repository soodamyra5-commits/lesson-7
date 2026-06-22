x=7
if type(x) is int:
    print(True)
else:
    print(False)

x=6.7
if type(x) is not float:
    print(True)
else:
    print(False)

x=100000000
y=100000000
print("address of x ",id(x))
print("address of y",id(y))
if (x is y):
    print("x and y belong to same identity")
y=30
print("address of y",id(y))
if (x is not y):
    print("x and y belong to differnet identities")