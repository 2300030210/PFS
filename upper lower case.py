Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> a="akhil"
>>> a.isupper()
False
>>> a.islower
<built-in method islower of str object at 0x0000022BBD7920A0>
9
>>> a.islower()
True
>>> b="python course"
>>> b.isalpha()
False
>>> b="pythoncourse"
>>> c="pythoncourse"
>>> c.isalpha()
True
>>> d=1234
>>> d.isdigit()
Traceback (most recent call last):
  File "<pyshell#10>", line 1, in <module>
    d.isdigit()
AttributeError: 'int' object has no attribute 'isdigit'
>>> d="1234"
>>> d.isdigital()
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    d.isdigital()
AttributeError: 'str' object has no attribute 'isdigital'. Did you mean: 'isdigit'?
>>> d.isdigit()
True
>>> f="Akhil"
>>> f.isallnum()
Traceback (most recent call last):
  File "<pyshell#15>", line 1, in <module>
    f.isallnum()
AttributeError: 'str' object has no attribute 'isallnum'. Did you mean: 'isalnum'?
>>> g="Akhil123"
>>> g.isallnum()
Traceback (most recent call last):
  File "<pyshell#17>", line 1, in <module>
    g.isallnum()
AttributeError: 'str' object has no attribute 'isallnum'. Did you mean: 'isalnum'?
