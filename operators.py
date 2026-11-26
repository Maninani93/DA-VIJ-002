Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#operators
#arthematic
a=2
b=4
print(a+b)
6
print(a-b)
-2
print(a*b)
8
print(a//b)
0
print(a/b)
0.5
print(a**b)
16
print(a%b)
2
#assignment
a=4
b=6
print(a+=b)
SyntaxError: invalid syntax
a+=b
a
10
a-=2
a
8
a*=3
a
24
a//=4
a
6
a**=2
a
36
a/=4
a
9.0
a%=3
a
0.0
a
0.0
a+=b
b
6
b-=2
b
4
b*=4
b
16
b//=6
b
2
b**=4
b
16

b/=5
b
3.2
b%=6
b
3.2
#comparision
a==6
True
a=6
b=8
a<b
True
a>b
False
a<=b
True
a>=b
False
a!=b
True
a==b
False
a=5
b=5
a==b
True
#logical
>>> a=3
>>> b=5
>>> a<b and b>a
True
>>> a<=b and b>=a
True
>>> a!=b and a==b
False
>>> a<b or b>a
True
>>> a<=b or b>=a
True
>>> a!=b or b==a
True
>>> a<b  not b>a
SyntaxError: invalid syntax
>>> not True
False
>>> not False
True
>>> True
True
>>> #identify
>>> a=4
>>> type(a) is int
True
>>> type(a) is not
SyntaxError: invalid syntax
>>> SyntaxError: invalid syntax
SyntaxError: invalid syntax
>>> type(a) is not int
False
>>> type(a) is not float
True
>>> type(a) is float
False
>>> #membership
>>> a=2,3,4,5,6,7,8,9,10
>>> 10 in a
True
>>> 6 in a
True
>>> 11 in a
False
>>> 11 not in a
True
