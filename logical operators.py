Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #logical operators
>>> a=10
>>> b=7
>>> a<b and b>a
False
>>> a<=b and b>=a
False
>>> a!=b and a==b
False
>>> a<b or b>a
False
>>> a>=b or b<=a
True
>>> a!=b or a==b
True
>>> not true
Traceback (most recent call last):
  File "<pyshell#9>", line 1, in <module>
    not true
NameError: name 'true' is not defined. Did you mean: 'True'?
>>> not True
False
>>> not False
True
