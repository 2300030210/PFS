Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #starts with and end with()
>>> a="java"
>>> a.startswith("j")
True
>>> a.endswith("a")
True
>>> #strip()
>>> #lstrip(), rstrip()]
>>> a="          Akhil       "
>>> a.strip()
'Akhil'
>>> a.lstrip()
'Akhil       '
>>> a.rstrip()
'          Akhil'
>>> #split()
>>> a="python java c c++"
>>> a.split()
['python', 'java', 'c', 'c++']
>>> b="i am in class room"
>>> b.split()
['i', 'am', 'in', 'class', 'room']
>>> #join()
>>> bb="vja","hyd",
>>> b="vja","hyd","vzg"
>>> "".join(b)
'vjahydvzg'
>>> " ".join(n)
Traceback (most recent call last):
  File "<pyshell#19>", line 1, in <module>
    " ".join(n)
NameError: name 'n' is not defined
>>> " ".join(b)
'vja hyd vzg'
>>> "k".join(b)
'vjakhydkvzg'
>>> c="python"
>>> "k".join()
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    "k".join()
TypeError: str.join() takes exactly one argument (0 given)
>>> "k".join(b)
'vjakhydkvzg'
>>> "k".join(c)
'pkyktkhkokn'
