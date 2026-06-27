Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #Assignment operators
>>> a=b
Traceback (most recent call last):
  File "<pyshell#1>", line 1, in <module>
    a=b
NameError: name 'b' is not defined
>>> a=3
>>> b=5
>>> a+b
8
>>> b+=a
>>> b
8
>>> b-=2
>>> b
6
>>> b*=2
>>> b
12
>>> b//=5
>>> b
2
>>> b/=6
>>> b
0.3333333333333333
>>> b**=7
>>> b
0.00045724737082761756
>>> b%=4
>>> b
0.00045724737082761756
>>> #then
>>> a=3
>>> b=5
>>> #now call a instaed of b
>>> a+b
8
>>> a+=4
>>> a
7
>>> a-=5
>>> a
2
>>> a*=4
>>> a
8
>>> a//=3
a
2
a/=3
a
0.6666666666666666
a**=6
a
0.08779149519890257
a%=10
a
0.08779149519890257
b
5
a
0.08779149519890257
