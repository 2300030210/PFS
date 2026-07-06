Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> a=[9,1,5,2,8,4,6,3,7,0]
>>> #[7,6,4,3,0,9,8,5,2,1]
>>> a.slicing(a)
Traceback (most recent call last):
  File "<pyshell#2>", line 1, in <module>
    a.slicing(a)
AttributeError: 'list' object has no attribute 'slicing'
>>> a=[9,1,5,2,8,4,6,3,7,0]
... >>> first=a[:5]
... >>> second=a[5:]
... >>> first.sort()
... >>> first.reverse()
... >>> second.sort()
... >>> second.reverse()
... >>> result=second+first
... >>> print(result)
... [7, 6, 4, 3, 0, 9, 8, 5, 2, 1]
SyntaxError: multiple statements found while compiling a single statement
