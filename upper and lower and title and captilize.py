Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #upper
>>> a="akhil"
>>> a.upper()
'AKHIL'
>>> #lower()
>>> b="ABHI"
>>> b.lower()
'abhi'
>>> c="python"
>>> c.upper("p)
...         
SyntaxError: unterminated string literal (detected at line 1)
>>> c.upper("p")
...         
Traceback (most recent call last):
  File "<pyshell#8>", line 1, in <module>
    c.upper("p")
TypeError: str.upper() takes no arguments (1 given)
>>> d="python course"
...         
>>> d.capitalize()
...         
'Python course'
>>> e="i am in the class"
...         
>>> e.title()
...         
'I Am In The Class'
