Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> a=3
>>> b=4
>>> a*b
12
>>> c=a*b
>>> print("the product is {}".formate(c))
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    print("the product is {}".formate(c))
AttributeError: 'str' object has no attribute 'formate'. Did you mean: 'format'?
>>> print("the product is {}".format(c))
the product is 12
>>> print(f"the product is {c}")
the product is 12
>>> print("the product is {}".format(a*b))
the product is 12
>>> print(f"the product is {a*b}")
the product is 12
