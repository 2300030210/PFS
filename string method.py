Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #string methods
>>> #len()
>>> a="Python"
>>> len(a)
6
>>> b="python course"
>>> len(b)
13
>>> c=""
>>> len(c)
0
>>> d=" "
>>> len(d)
1
>>> #count()
>>> a="twinkle twinkle little star"
>>> a.count="twinkle"
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    a.count="twinkle"
AttributeError: 'str' object attribute 'count' is read-only
>>> a.count=("twinkle")
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    a.count=("twinkle")
AttributeError: 'str' object attribute 'count' is read-only
